---

title: "gtester(1)"
name: "gtester"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtester/"
description: "gtester – test running utility"
---

<p>gtester - test running utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtester [OPTION…] test-program</code></pre><h2>DESCRIPTION</h2>
<p><b>gtester</b> is a utility to run unit tests that have been written using the GLib test framework.</p>
<p>Since GLib 2.62, <b>gtester-report</b> is deprecated. Use TAP for reporting test results instead, and feed it to the test harness provided by your build system.</p>
<p>When called with the <b>-o</b> option, <b>gtester</b> writes an XML report of the test results, which can be converted into HTML using the <b>gtester-report</b> utility.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p> <p>Print help and exit.</p><p><b>-v</b>, <b>--verbose</b></p> <p>Print version information and exit.</p><p><b>--g-fatal-warnings</b></p> <p>Make warnings fatal.</p><p><b>-k</b>, <b>--keep-going</b></p> <p>Continue running after tests failed.</p><p><b>-l</b></p> <p>List paths of available test cases.</p><p><b>-m=&lt;MODE&gt;</b></p> <p>Run test cases in <b>MODE</b>, which can be one of:</p>
<ul> <li><b>perf</b> <p>Run performance tests.</p> </li> <li><b>slow</b>, <b>thorough</b> <p>Run slow tests, or repeat non-deterministic tests more often.</p> </li> <li><b>quick</b> <p>Do not run slow or performance tests, or do extra repeats of non-deterministic tests (default).</p> </li> <li><b>undefined</b> <p>Run test cases that deliberately provoke checks or assertion failures, if implemented (default).</p> </li> <li><b>no-undefined</b> <p>Do not run test cases that deliberately provoke checks or assertion failures.</p> </li>
</ul>
<p><b>-p=&lt;TEST-PATH&gt;</b></p> <p>Only run test cases matching <b>TEST-PATH</b>.</p><p><b>-s=&lt;TEST-PATH&gt;</b></p> <p>Skip test cases matching <b>TEST-PATH</b>.</p><p><b>--seed=&lt;SEED-STRING&gt;</b></p> <p>Run all test cases with random number seed <b>SEED-STRING</b>.</p><p><b>-o=&lt;LOG-FILE&gt;</b></p> <p>Write the test log to <b>LOG-FILE</b>.</p><p><b>-q</b>, <b>--quiet</b></p> <p>Suppress per-test-binary output.</p><p><b>--verbose</b></p> <p>Report success per testcase.</p><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gtester-report/">gtester-report</a>(1) &lt;man:<a href="/docs/linux/man/1-gtester-report/">gtester-report</a>(1)&gt;</p>
