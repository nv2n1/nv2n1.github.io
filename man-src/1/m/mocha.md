---
title: "mocha(1)"
name: "mocha"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mocha/"
description: "mocha – simple, flexible, fun test framework"
---

<p>mocha – simple, flexible, fun test framework</p> <h2>DESCRIPTION</h2>
<p>mocha [spec..]</p>
<p>Run tests with Mocha</p>
<p>Commands</p>
<dl> 
<dt>mocha inspect [spec..]</dt> 
<dd>Run tests with Mocha [default]</dd> 
<dt>mocha init &lt;path&gt;</dt> 
<dd>create a client-side Mocha setup at &lt;path&gt;</dd>
</dl>
<p>Rules &amp; Behavior</p>
<dl> 
<dt><b>--allow-uncaught</b></dt> 
<dd>Allow uncaught errors to propagate [boolean]</dd> 
<dt><b>-A</b>, <b>--async-only</b></dt> 
<dd>Require all tests to use a callback (async) or return a Promise [boolean]</dd> 
<dt><b>-b</b>, <b>--bail</b></dt> 
<dd>Abort (&quot;bail&quot;) after first test failure [boolean]</dd> 
<dt><b>--check-leaks</b></dt> 
<dd>Check for global variable leaks [boolean]</dd> 
<dt><b>--delay</b></dt> 
<dd>Delay initial execution of root suite [boolean]</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Report tests without executing them[boolean]</dd> 
<dt><b>--exit</b></dt> 
<dd>Force Mocha to quit after tests complete [boolean]</dd> 
<dt><b>--pass-on-failing-test-suite</b></dt> 
<dd>Not fail test run if tests were failed [boolean] [default: false]</dd> 
<dt><b>--fail-hook-affected-tests</b></dt> 
<dd>Report tests as failed when affected by hook failures (before/beforeEach) [boolean]</dd> 
<dt><b>--fail-zero</b></dt> 
<dd>Fail test run if no test(s) encountered [boolean]</dd> 
<dt><b>--forbid-only</b></dt> 
<dd>Fail if exclusive test(s) encountered [boolean]</dd> 
<dt><b>--forbid-pending</b></dt> 
<dd>Fail if pending test(s) encountered[boolean]</dd> 
<dt><b>--global</b>, <b>--globals</b></dt> 
<dd>List of allowed global variables [array]</dd> 
<dt><b>-j</b>, <b>--jobs</b></dt> 
<dd>Number of concurrent jobs for <b>--parallel</b>; use 1 to run in serial</dd>
<dd>[number] [default: (number of CPU cores - 1)]</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--parallel</b></dt> 
<dd>Run tests in parallel [boolean]</dd> 
<dt><b>--posix-exit-codes</b></dt> 
<dd>Use POSIX and UNIX shell exit codes as Mocha's return value [boolean]</dd> 
<dt><b>--retries</b></dt> 
<dd>Retry failed tests this many times [number]</dd> 
<dt><b>-s</b>, <b>--slow</b></dt> 
<dd>Specify &quot;slow&quot; test threshold (in milliseconds) [string] [default: 75]</dd> 
<dt><b>-t</b>, <b>--timeout</b>, <b>--timeouts</b></dt> 
<dd>Specify test timeout threshold (in milliseconds) [string] [default: 2000]</dd> 
<dt><b>-u</b>, <b>--ui</b></dt> 
<dd>Specify user interface [string] [default: &quot;bdd&quot;]</dd>
</dl>
<p>Reporting &amp; Output</p>
<dl> 
<dt><b>-c</b>, <b>--color</b>, <b>--colors</b></dt> 
<dd>Force-enable color output [boolean]</dd> 
<dt><b>--diff</b></dt> 
<dd>Show diff on failure [boolean] [default: true]</dd> 
<dt><b>--full-trace</b></dt> 
<dd>Display full stack traces [boolean]</dd> 
<dt><b>--inline-diffs</b></dt> 
<dd>Display actual/expected differences inline within each string [boolean]</dd> 
<dt><b>-R</b>, <b>--reporter</b></dt> 
<dd>Specify reporter to use [string] [default: &quot;spec&quot;]</dd> 
<dt><b>-O</b>, <b>--reporter-option</b>,</dt> 
<dd>Reporter-specific options</dd> 
<dt><b>--reporter-options</b></dt> 
<dd>(&lt;k=v,[k1=v1,..]&gt;) [array]</dd>
</dl>
<p>Configuration</p>
<dl> 
<dt><b>--config</b></dt> 
<dd>Path to config file [string] [default: (nearest rc file)]</dd> 
<dt><b>-n</b>, <b>--node-option</b></dt> 
<dd>Node or V8 option (no leading &quot;--&quot;) [array]</dd> 
<dt><b>--package</b></dt> 
<dd>Path to package.json for config [string]</dd>
</dl>
<p>File Handling</p>
<dl> 
<dt><b>--extension</b></dt> 
<dd>File extension(s) to load [array] [default: [&quot;js&quot;,&quot;cjs&quot;,&quot;mjs&quot;]]</dd> 
<dt><b>--file</b></dt> 
<dd>Specify file(s) to be loaded prior to root suite execution [array] [default: (none)]</dd> 
<dt><b>--ignore</b>, <b>--exclude</b></dt> 
<dd>Ignore file(s) or glob pattern(s) [array] [default: (none)]</dd> 
<dt><b>--recursive</b></dt> 
<dd>Look for tests in subdirectories [boolean]</dd> 
<dt><b>-r</b>, <b>--require</b></dt> 
<dd>Require module [array] [default: (none)]</dd> 
<dt><b>-S</b>, <b>--sort</b></dt> 
<dd>Sort test files [boolean]</dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Watch files in the current working directory for changes [boolean]</dd> 
<dt><b>--watch-files</b></dt> 
<dd>List of paths or globs to watch [array]</dd> 
<dt><b>--watch-ignore</b></dt> 
<dd>List of paths or globs to exclude from watching [array] [default: [&quot;node_modules&quot;,&quot;.git&quot;]]</dd>
</dl>
<p>Test Filters</p>
<dl> 
<dt><b>-f</b>, <b>--fgrep</b></dt> 
<dd>Only run tests containing this string [string]</dd> 
<dt><b>-g</b>, <b>--grep</b></dt> 
<dd>Only run tests matching this string or regexp [string]</dd> 
<dt><b>-i</b>, <b>--invert</b></dt> 
<dd>Inverts <b>--grep</b> and <b>--fgrep</b> matches [boolean]</dd>
</dl>
<p>Positional Arguments</p>
<dl> 
<dt>spec</dt> 
<dd>One or more files, directories, or globs to test</dd>
<dd>[array] [default: [&quot;test&quot;]]</dd></dl>
<p>Other Options</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage information &amp; exit [boolean]</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version number &amp; exit [boolean]</dd> 
<dt><b>--list-interfaces</b></dt> 
<dd>List built-in user interfaces &amp; exit [boolean]</dd> 
<dt><b>--list-reporters</b></dt> 
<dd>List built-in reporters &amp; exit [boolean]</dd>
</dl>
<p>Mocha Resources</p>
<dl> 
 
<dd>Chat: https://discord.gg/KeDn2uXhER</dd> 
 
<dd>GitHub: https://github.com/mochajs/mocha.git</dd> 
 
<dd>Docs: https://mochajs.org/</dd>
</dl>
