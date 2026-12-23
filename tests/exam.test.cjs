const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.resolve(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];

function app() {
  let now = 1_000_000;
  let nextTimerId = 0;
  let reduceMotion = false;
  const timers = new Map();
  const eventListeners = new Map();
  const confettiCalls = [];
  let confettiResetCount = 0;
  const summaryClasses = [];
  const removedSummaryClasses = [];
  const summaryClassSet = new Set();
  const elements = {
    app: { innerHTML: '' },
    footer: { textContent: '' },
    examTimer: { textContent: '', className: '' },
    resultSummary: { classList: {
      add: name => {
        if (!summaryClassSet.has(name)) summaryClasses.push(name);
        summaryClassSet.add(name);
      },
      remove: name => {
        if (summaryClassSet.delete(name)) removedSummaryClasses.push(name);
      }
    } },
    languageControl: { setAttribute() {} }
  };
  const document = {
    documentElement: {},
    getElementById: id => elements[id],
    querySelectorAll: () => [],
    addEventListener() {}
  };
  function dispatchWindowEvent(type) {
    for (const listener of [...(eventListeners.get(type) || [])]) {
      listener.handler({ type });
      if (listener.once) window.removeEventListener(type, listener.handler);
    }
  }
  const window = {
    scrollY: 0,
    scrollTo() {
      if (this.scrollY > 0) {
        this.scrollY = 0;
        dispatchWindowEvent('scroll');
      }
    },
    addEventListener(type, handler, options) {
      const listeners = eventListeners.get(type) || [];
      listeners.push({ handler, once: options && options.once });
      eventListeners.set(type, listeners);
    },
    removeEventListener(type, handler) {
      eventListeners.set(type, (eventListeners.get(type) || []).filter(listener => listener.handler !== handler));
    },
    matchMedia: () => ({ matches: reduceMotion }),
    confetti: Object.assign(options => confettiCalls.push(options), {
      reset: () => { confettiResetCount++; }
    })
  };
  const context = vm.createContext({
    document,
    localStorage: { getItem: () => null, setItem() {} },
    navigator: { language: 'en' },
    console: { error() {} },
    window,
    Date: class extends Date { static now() { return now; } },
    setInterval: callback => {
      const id = ++nextTimerId;
      timers.set(id, callback);
      return id;
    },
    clearInterval: id => timers.delete(id)
  });
  for (const name of ['questions-data.js', 'questions-ja-data.js']) {
    vm.runInContext(fs.readFileSync(path.join(root, name), 'utf8'), context);
  }
  vm.runInContext(script, context);
  return {
    context,
    elements,
    confettiCalls,
    summaryClasses,
    removedSummaryClasses,
    setReducedMotion: value => { reduceMotion = value; },
    setScrollY: value => { window.scrollY = value; },
    run: code => vm.runInContext(code, context),
    advance: milliseconds => {
      now += milliseconds;
      for (const callback of [...timers.values()]) callback();
    },
    timerCount: () => timers.size,
    confettiResetCount: () => confettiResetCount,
    dispatch: dispatchWindowEvent
  };
}

test('every certification generates distinct, correctly weighted scored and trial questions', () => {
  const { run } = app();
  const quotas = {
    'cca-f': [[16, 11, 12, 12, 9], [3, 2, 2, 2, 1]],
    'ccao-f': [[9, 12, 9, 11, 9, 10], [2, 2, 1, 2, 1, 2]],
    'ccar-p': [[11, 8, 13, 10, 9, 4, 5], [2, 1, 2, 2, 1, 1, 1]],
    'ccdv-f': [[10, 12, 5, 6, 7, 9, 5, 6], [2, 2, 1, 1, 1, 1, 1, 1]],
    'ccdv-p': [[10, 12, 7, 6, 7, 5, 7, 6], [2, 2, 1, 1, 1, 1, 1, 1]]
  };
  for (const [cert, [scored, trial]] of Object.entries(quotas)) {
    for (let attempt = 0; attempt < 10; attempt++) {
      run(`state = { questions: loadExam('${cert}') }`);
      const questions = JSON.parse(run(`JSON.stringify(state.questions.map(q =>
        ({ stem: q.stem, domain: domainNum(q), unscored: q.unscored })))`));
      assert.equal(questions.length, 70, cert);
      assert.equal(new Set(questions.map(q => q.stem.trim().replace(/\s+/g, ' ').toLowerCase())).size, 70, cert);
      assert.equal(questions.filter(q => q.unscored).length, 10, cert);
      for (let i = 0; i < scored.length; i++) {
        assert.equal(questions.filter(q => q.domain === i + 1 && !q.unscored).length, scored[i], cert);
        assert.equal(questions.filter(q => q.domain === i + 1 && q.unscored).length, trial[i], cert);
      }
    }
  }
});

test('exam scoring excludes trial questions and reveals them only in review', () => {
  const { run, elements, timerCount } = app();
  run(`startQuiz('ccdv-p', 'generated', 'exam')`);
  assert.equal(run('state.questions.length'), 70);
  assert.equal(run('EXAM_DURATION_SECONDS'), 120 * 60);
  assert.equal(elements.examTimer.textContent, 'Time remaining: 120:00');
  assert.equal(timerCount(), 1);
  assert.doesNotMatch(elements.app.innerHTML, /Unscored/);
  run(`state.answers = state.questions.map(q => q.unscored ? [] : [...q.correct]);
       state.graded = grade(); state.view = 'result'; state.onlyWrong = false; render()`);
  assert.equal(run('state.graded.correct'), 60);
  assert.equal(run('state.graded.scoredTotal'), 60);
  assert.equal(run('state.graded.scaled'), 1000);
  const unscoredNumbers = JSON.parse(run(`JSON.stringify(state.questions.flatMap((q, i) => q.unscored ? [i + 1] : []))`));
  assert.ok(elements.app.innerHTML.includes(`Unscored questions: ${unscoredNumbers.join(', ')}`));
  assert.equal(run('Object.values(state.graded.domains).reduce((n, d) => n + d.total, 0)'), 60);
  assert.equal((elements.app.innerHTML.match(/bg-amber-200 px-2 py-0\.5 font-semibold text-amber-900/g) || []).length, 10);
  assert.equal((elements.app.innerHTML.match(/border-amber-300 bg-amber-50/g) || []).length, 10);
  assert.match(elements.app.innerHTML, /60\/60/);
  run(`state.answers = state.questions.map(q => q.unscored ? [...q.correct] : []);
       state.graded = grade()`);
  assert.equal(run('state.graded.correct'), 0);
  assert.equal(run('state.graded.scaled'), 100);
  run('clearExamTimer()');
});

test('domain performance colors use the requested exclusive thresholds', () => {
  const { run } = app();
  const classes = JSON.parse(run(`JSON.stringify([24.99, 25, 49.99, 50, 79.99, 80].map(domainPerformanceClass))`));
  assert.deepEqual(classes, [
    'bg-red-100',
    'bg-orange-100',
    'bg-orange-100',
    'bg-yellow-100',
    'bg-yellow-100',
    ''
  ]);
});

test('result explanations show all languages without inventing missing translations', () => {
  const { run, elements } = app();
  run(`startQuiz('cca-f', 'generated', '0');
       state.questions = state.questions.slice(0, 1);
       state.answers = [[]];
       state.questions[0].explanation = 'English <answer>';
       state.questions[0].vi.explanation = 'Vietnamese answer';
       state.questions[0].ja.explanation = 'Japanese answer';
       state.graded = grade(); state.view = 'result'; state.onlyWrong = false;`);
  for (const language of ['en', 'vi', 'ja']) {
    run(`lang = '${language}'; render()`);
    const result = elements.app.innerHTML;
    assert.match(result, /EN:<\/span> <span lang="en">English &lt;answer&gt;<\/span>/);
    assert.match(result, /VI:<\/span> <span lang="vi">Vietnamese answer<\/span>/);
    assert.match(result, /JA:<\/span> <span lang="ja">Japanese answer<\/span>/);
  }
  run(`delete state.questions[0].ja; state.questions[0].vi.explanation = ''; lang = 'vi'; render()`);
  assert.match(elements.app.innerHTML, /VI:<\/span> Chưa có giải thích/);
  assert.match(elements.app.innerHTML, /JA:<\/span> Chưa có giải thích/);
  assert.match(elements.app.innerHTML, /EN:<\/span> <span lang="en">English &lt;answer&gt;<\/span>/);
});

test('result cards provide the other two question translations and report missing translations', () => {
  const { run, elements } = app();
  run(`startQuiz('cca-f', 'generated', '0');
       state.questions = state.questions.slice(0, 1);
       state.answers = [state.questions[0].correct.slice()];
       state.questions[0].stem = 'English question';
       state.questions[0].vi.stem = 'Vietnamese question';
       state.questions[0].ja.stem = 'Japanese question';
       state.questions[0].options[0] = 'English <option>';
       state.questions[0].vi.options[0] = 'Vietnamese option';
       state.questions[0].ja.options[0] = 'Japanese option';
       state.graded = grade(); state.view = 'result'; state.onlyWrong = false;`);
  for (const [language, otherLanguages] of [
    ['en', ['vi', 'ja']], ['vi', ['en', 'ja']], ['ja', ['en', 'vi']]
  ]) {
    run(`lang = '${language}'; render()`);
    const result = elements.app.innerHTML;
    const panel = result.match(/<div id="result-translations-0" hidden[\s\S]*?<\/section>\s*<\/div>/)?.[0];
    assert.ok(panel);
    assert.match(result, /data-result-translations="0" aria-expanded="false" aria-controls="result-translations-0"/);
    for (const code of otherLanguages) assert.match(panel, new RegExp(`<section class="space-y-2" lang="${code}">`));
    assert.doesNotMatch(panel, new RegExp(`<section class="space-y-2" lang="${language}">`));
    if (otherLanguages.includes('en')) assert.match(panel, /English &lt;option&gt;/);
    if (otherLanguages.includes('vi')) assert.match(panel, /Vietnamese question[\s\S]*Vietnamese option/);
    if (otherLanguages.includes('ja')) assert.match(panel, /Japanese question[\s\S]*Japanese option/);
    assert.match(panel, /border-emerald-400 bg-emerald-50/);
  }
  run(`delete state.questions[0].ja; lang = 'vi'; render()`);
  assert.match(elements.app.innerHTML, /<section class="space-y-2" lang="ja">[\s\S]*?Chưa có bản dịch/);
});

test('pass confetti repeats until dismissal and fail uses a persistent somber effect', () => {
  const { run, confettiCalls, summaryClasses, removedSummaryClasses, setReducedMotion, timerCount, advance, dispatch } = app();
  run('playResultEffect(true)');
  assert.equal(confettiCalls.length, 3);
  assert.equal(confettiCalls.reduce((sum, burst) => sum + burst.particleCount, 0), 154);
  assert.equal(timerCount(), 1);
  assert.ok(confettiCalls.every(burst => burst.disableForReducedMotion));
  advance(420);
  assert.equal(confettiCalls.length, 5);
  dispatch('wheel');
  assert.equal(timerCount(), 0);
  run('playResultEffect(false)');
  assert.equal(confettiCalls.length, 5);
  assert.equal(timerCount(), 0);
  assert.deepEqual(summaryClasses, ['result-fail-effect']);
  advance(900);
  assert.equal(confettiCalls.length, 5);
  dispatch('scroll');
  assert.equal(timerCount(), 0);
  assert.deepEqual(removedSummaryClasses, ['result-fail-effect']);
  setReducedMotion(true);
  run('playResultEffect(true); playResultEffect(false)');
  assert.equal(confettiCalls.length, 5);
  assert.equal(timerCount(), 0);
  assert.deepEqual(summaryClasses, ['result-fail-effect']);
});

test('submitting a passed or failed quiz runs until dismissed by scroll', () => {
  const passed = app();
  passed.setScrollY(100);
  passed.run(`startQuiz('cca-f', 'generated', '0');
              state.answers = state.questions.map(q => [...q.correct]); finishQuiz()`);
  assert.equal(passed.run('state.view'), 'result');
  assert.equal(passed.confettiCalls.length, 3);
  assert.equal(passed.timerCount(), 1);
  passed.dispatch('wheel');
  assert.equal(passed.timerCount(), 0);

  const failed = app();
  failed.run(`startQuiz('cca-f', 'generated', '0');
              state.answers = state.questions.map(() => []); finishQuiz()`);
  assert.equal(failed.run('state.view'), 'result');
  assert.equal(failed.confettiCalls.length, 0);
  assert.equal(failed.timerCount(), 0);
  assert.deepEqual(failed.summaryClasses, ['result-fail-effect']);
  assert.match(failed.elements.app.innerHTML, /Review the highlighted domains and try again/);
  failed.dispatch('scroll');
  assert.equal(failed.timerCount(), 0);
  assert.deepEqual(failed.removedSummaryClasses, ['result-fail-effect']);
});

test('exam countdown automatically submits answered questions when time expires', () => {
  const { run, elements, advance, timerCount, dispatch } = app();
  run(`startQuiz('cca-f', 'generated', 'exam')`);
  const scoredIndex = run('state.questions.findIndex(q => !q.unscored)');
  run(`state.answers[${scoredIndex}] = [...state.questions[${scoredIndex}].correct]`);
  assert.equal(elements.examTimer.textContent, 'Time remaining: 120:00');
  advance(119 * 60 * 1000 + 59 * 1000);
  assert.equal(run('state.view'), 'quiz');
  assert.equal(elements.examTimer.textContent, 'Time remaining: 00:01');
  advance(1000);
  assert.equal(run('state.view'), 'result');
  assert.equal(run('state.timeExpired'), true);
  assert.equal(run('state.graded.scoredTotal'), 60);
  assert.equal(run('state.graded.correct'), 1);
  assert.equal(run('Object.values(state.graded.domains).reduce((n, d) => n + d.total, 0)'), 60);
  assert.match(elements.app.innerHTML, /Time expired\. Your answered questions were submitted and scored automatically\./);
  assert.equal(timerCount(), 0);
  dispatch('wheel');
  assert.equal(timerCount(), 0);
});

test('insufficient questions reports an error instead of generating a short exam', () => {
  const { run, elements } = app();
  run(`window.QUESTION_DATA['ccdv-p'].generated[0].questions = [];
       startQuiz('ccdv-p', 'generated', 'exam')`);
  assert.equal(run('state.view'), 'error');
  assert.match(elements.app.innerHTML, /not enough unique guide-based questions/i);
});

test('regular practice scoring and all three languages remain available', () => {
  const { run, elements } = app();
  run(`startQuiz('cca-f', 'generated', '0');
       state.answers = state.questions.map(q => [...q.correct]); state.graded = grade()`);
  assert.equal(run('state.timerId'), undefined);
  assert.equal(run('state.graded.correct'), run('state.questions.length'));
  assert.equal(run('state.graded.scoredTotal'), run('state.questions.length'));
  for (const lang of ['en', 'vi', 'ja']) {
    run(`lang = '${lang}'; state = { view: 'home' }; render()`);
    assert.equal((elements.app.innerHTML.match(/data-exam=/g) || []).length, 5);
    assert.ok(elements.app.innerHTML.includes(run(`T.${lang}.exam`)));
  }
});
