---
title: "ava(1)"
name: "ava"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ava/"
description: "AVA – Test runner for Node.js with a concise API"
---

<p><b>AVA</b> - Test runner for Node.js with a concise API</p>
<p>Translations: <a href="https://github.com/avajs/ava-docs/blob/main/fr_FR/docs/05-command-line.md"><i>Français</i></a></p> <h2>SYNOPSIS</h2>
<pre><code>ava [&lt;pattern&gt;...]
ava debug [&lt;pattern&gt;...]
ava reset-cache
Commands:
  ava [&lt;pattern&gt;...]        Run tests                                  [default]
  ava debug [&lt;pattern&gt;...]  Activate Node.js inspector and run a single test
                            file
  ava reset-cache           Delete any temporary files and state kept by AVA,
                            then exit
Positionals:
  pattern  Select which test files to run. Leave empty if you want AVA to run
           all test files as per your configuration. Accepts glob patterns,
           directories that (recursively) contain test files, and file paths
           optionally suffixed with a colon and comma-separated numbers and/or
           ranges identifying the 1-based line(s) of specific tests to run
                                                                        [string]
Options:
      --version            Show version number                         [boolean]
      --color              Force color output                          [boolean]
      --config             Specific JavaScript file for AVA to read its config
                           from, instead of using package.json or ava.config.*
                           files
      --help               Show help                                   [boolean]
  -c, --concurrency        Max number of test files running at the same time
                           (default: CPU cores)                         [number]
      --fail-fast          Stop after first test failure               [boolean]
  -m, --match              Only run tests with matching title (can be repeated)
                                                                        [string]
      --no-worker-threads  Don't use worker threads                    [boolean]
      --node-arguments     Additional Node.js arguments for launching worker
                           processes (specify as a single string)       [string]
  -s, --serial             Run tests serially                          [boolean]
  -t, --tap                Generate TAP output                         [boolean]
  -T, --timeout            Set global timeout (milliseconds or human-readable,
                           e.g. 10s, 2m)                                [string]
  -u, --update-snapshots   Update snapshots                            [boolean]
  -v, --verbose            Enable verbose output (default)             [boolean]
  -w, --watch              Re-run tests when files change              [boolean]
Examples:
  ava
  ava test.js
  ava test.js:4,7-9</code></pre><h2>DESCRIPTION</h2>
<p>AVA searches for test files using the following patterns:</p>
 <ul> <li><b>test.js</b></li> <li><b>src/test.js</b></li> <li><b>source/test.js</b></li> <li><b>**/test-*.js</b></li> <li><b>**/*.spec.js</b></li> <li><b>**/*.test.js</b></li> <li><b>**/test/**/*.js</b></li> <li><b>**/tests/**/*.js</b></li> <li><b>**/__tests__/**/*.js</b>  </li>
</ul> <p>Files inside <b>node_modules</b> are <i>always</i> ignored. So are files starting with <b>_</b> or inside of directories that start with a single <b>_</b>. Additionally, files matching these patterns are ignored by default, unless different patterns are configured:</p>
 <ul> <li><b>**/__tests__/**/__helper__/**/*</b></li> <li><b>**/__tests__/**/__helpers__/**/*</b></li> <li><b>**/__tests__/**/__fixture__/**/*</b></li> <li><b>**/__tests__/**/__fixtures__/**/*</b></li> <li><b>**/test/**/helper/**/*</b></li> <li><b>**/test/**/helpers/**/*</b></li> <li><b>**/test/**/fixture/**/*</b></li> <li><b>**/test/**/fixtures/**/*</b></li> <li><b>**/tests/**/helper/**/*</b></li> <li><b>**/tests/**/helpers/**/*</b></li> <li><b>**/tests/**/fixture/**/*</b></li> <li><b>**/tests/**/fixtures/**/*</b>  </li>
</ul> <p>When using <b>npm test</b>, you can pass positional arguments directly <b>npm test test2.js</b>, but flags needs to be passed like <b>npm test -- --verbose</b>.</p> <h2>Running tests with matching titles</h2>
<p><a href="https://stackblitz.com/github/avajs/ava/tree/main/examples/matching-titles?file=test.js&amp;terminal=test&amp;view=editor"><i>![Open in StackBlitz](https://developer.stackblitz.com/img/open_in_stackblitz.svg)</i></a></p>
<p>The <b>--match</b> flag allows you to run just the tests that have a matching title. This is achieved with simple wildcard patterns. Patterns are case insensitive. See <a href="https://github.com/sindresorhus/matcher"><i>`matcher`</i></a> for more details.</p>
<p>Match titles ending with <b>foo</b>:</p> <pre>npx ava --match='*foo'</pre> <p>Match titles starting with <b>foo</b>:</p> <pre>npx ava --match='foo*'</pre> <p>Match titles containing <b>foo</b>:</p> <pre>npx ava --match='*foo*'</pre> <p>Match titles that are <i>exactly</i> <b>foo</b> (albeit case insensitively):</p> <pre>npx ava --match='foo'</pre> <p>Match titles not containing <b>foo</b>:</p> <pre>npx ava --match='!*foo*'</pre> <p>Match titles starting with <b>foo</b> and ending with <b>bar</b>:</p> <pre>npx ava --match='foo*bar'</pre> <p>Match titles starting with <b>foo</b> or ending with <b>bar</b>:</p> <pre>npx ava --match='foo*' --match='*bar'</pre> <p>Note that a match pattern takes precedence over the <b>.only</b> modifier. Only tests with an explicit title are matched. Tests without titles or whose title is derived from the implementation function will be skipped when <b>--match</b> is used.</p>
<p>Here's what happens when you run AVA with a match pattern of <b>*oo*</b> and the following tests:</p> <pre>test('foo will run', t =&gt; {
	t.pass();
});
test('moo will also run', t =&gt; {
	t.pass();
});
test.only('boo will run but not exclusively', t =&gt; {
	t.pass();
});
// Won't run, no title
test(function (t) {
	t.fail();
});
// Won't run, no explicit title
test(function foo(t) {
	t.fail();
});</pre> <h2>Running tests at specific line numbers</h2>
<p><a href="https://stackblitz.com/github/avajs/ava/tree/main/examples/specific-line-numbers?file=test.js&amp;terminal=test&amp;view=editor"><i>![Open in StackBlitz](https://developer.stackblitz.com/img/open_in_stackblitz.svg)</i></a></p>
<p>AVA lets you run tests exclusively by referring to their line numbers. Target a single line, a range of lines or both. You can select any line number of a test.</p>
<p>The format is a comma-separated list of <b>[X|Y-Z]</b> where <b>X</b>, <b>Y</b> and <b>Z</b> are integers between <b>1</b> and the last line number of the file.</p>
<p>This feature is only available from the command line.</p> <h3>Running a single test</h3>
<p>To only run a particular test in a file, append the line number of the test to the path or pattern passed to AVA.</p>
<p>Given the following test file:</p>
<p><b>test.js</b></p> <pre>1: test('unicorn', t =&gt; {
2:   t.pass();
3: });
4:
5: test('rainbow', t =&gt; {
6:  t.fail();
7: });</pre> <p>Running <b>npx ava test.js:2</b> for would run the <b>unicorn</b> test. In fact you could use any line number between <b>1</b> and <b>3</b>.</p> <h3>Running multiple tests</h3>
<p>To run multiple tests, either target them one by one or select a range of line numbers. As line numbers are given per file, you can run multiple files with different line numbers for each file. If the same file is provided multiple times, line numbers are merged and only run once.</p> <h3>Examples</h3>
<p>Single line numbers:</p> <pre>npx ava test.js:2,9</pre> <p>Range:</p> <pre>npx ava test.js:4-7</pre> <p>Mix of single line number and range:</p> <pre>npx ava test.js:4,9-12</pre> <p>Different files:</p> <pre>npx ava test.js:3 test2.js:4,7-9</pre> <p>When running a file with and without line numbers, line numbers take precedence.</p> <h2>Resetting AVA's cache</h2>
<p>AVA maintains some temporary state. You can clear this state by running:</p> <pre>npx ava reset-cache</pre> <p>This deletes all files in the <b>node_modules/.cache/ava</b> directory.</p> <h2>Reporters</h2>
<p>AVA uses a human readable reporter by default: &lt;img src=&quot;../media/verbose-reporter.png&quot; width=&quot;294&quot;&gt;.SS TAP reporter</p>
<p><a href="https://stackblitz.com/github/avajs/ava/tree/main/examples/tap-reporter?file=test.js&amp;terminal=test&amp;view=editor"><i>![Open in StackBlitz](https://developer.stackblitz.com/img/open_in_stackblitz.svg)</i></a></p>
<p>AVA supports the TAP format and thus is compatible with <a href="https://github.com/sindresorhus/awesome-tap#reporters"><i>any TAP reporter</i></a>. Use the <b>--tap</b> flag to enable TAP output.</p> <pre>$ npx ava --tap | npx tap-nyan</pre><p>&lt;img src=&quot;../media/tap-reporter.png&quot; width=&quot;420&quot;&gt;.P Please note that the TAP reporter is unavailable when using <a href="./recipes/watch-mode.md"><i>watch mode</i></a>.</p><h2>Node arguments</h2>
<p>The <b>--node-arguments</b> argument may be used to specify additional arguments for launching worker processes. These are combined with the <b>nodeArguments</b> configuration and any arguments passed to the <b>node</b> binary when starting AVA.</p>
<p><b>Only pass trusted values.</b></p>
<p>Specify the arguments as a single string:</p> <pre>npx ava --node-arguments=&quot;--throw-deprecation --zero-fill-buffers&quot;</pre> <p><b>Only pass trusted values.</b></p>
