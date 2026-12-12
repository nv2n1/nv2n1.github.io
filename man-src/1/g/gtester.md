---

title: "gtester(1)"
name: "gtester"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtester/"
description: "gtester – test running utility"
---

<p> gtester &#8211; test running utility </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gtester</code> [OPTION&#8230;] [testprogram]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>gtester</code></p>
<dd>is a utility to run unit tests that have been written using the GLib test framework. </dd>
<p> Since GLib 2.62, <code>gtester-report</code> is deprecated. Use TAP for reporting test results instead, and feed it to the test harness provided by your build system. </p>
<p> When called with the <code>-o</code> option, <code>gtester</code> writes an XML report of the test results, which can be converted into HTML using the <code>gtester-report</code> utility.</p>
<h2>OPTIONS</h2>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> print help and exit</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> print version information and exit</dd></dl>
<p> <code>--g-fatal-warnings</code></p>
<dl>
<dd> make warnings fatal</dd></dl>
<p> <code>-k</code>, <code>--keep-going</code></p>
<dl>
<dd> continue running after tests failed</dd></dl>
<p> <code>-l</code></p>
<dl>
<dd> list paths of available test cases</dd></dl>
<p> <code>-m=</code><i>MODE</i></p>
<dl>
<dd> run test cases in <i>MODE</i>, which can be one of: </dd>
<p> <code>perf</code></p>
<dl>
<dd> run performance tests</dd></dl>
<p> <code>slow</code>, <code>thorough</code></p>
<dl>
<dd> run slow tests, or repeat non-deterministic tests more often</dd></dl>
<p> <code>quick</code></p>
<dl>
<dd> do not run slow or performance tests, or do extra repeats of non-deterministic tests (default)</dd></dl>
<p> <code>undefined</code></p>
<dl>
<dd> run test cases that deliberately provoke checks or assertion failures, if implemented (default)</dd></dl>
<p> <code>no-undefined</code></p>
<dl>
<dd> do not run test cases that deliberately provoke checks or assertion failures</dd></dl>
</dl>
<p> <code>-p=</code><i>TESTPATH</i></p>
<dl>
<dd> only run test cases matching <i>TESTPATH</i></dd></dl>
<p> <code>-s=</code><i>TESTPATH</i></p>
<dl>
<dd> skip test cases matching <i>TESTPATH</i></dd></dl>
<p> <code>--seed=</code><i>SEEDSTRING</i></p>
<dl>
<dd> run all test cases with random number seed <i>SEEDSTRING</i></dd></dl>
<p> <code>-o=</code><i>LOGFILE</i></p>
<dl>
<dd> write the test log to <i>LOGFILE</i></dd></dl>
<p> <code>-q</code>, <code>--quiet</code></p>
<dl>
<dd> suppress per test binary output</dd></dl>
<p> <code>--verbose</code></p>
<dl>
<dd> report success per testcase</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gtester-report/">gtester-report</a></code>(1) </p>
