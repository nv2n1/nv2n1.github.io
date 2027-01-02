---
title: "IO::Async::LoopTests(3)"
name: "io-async-looptests"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-looptests/"
description: "\"IO::Async::LoopTests\" – acceptance testing for IO::Async::Loop subclasses"
---

<p>&quot;IO::Async::LoopTests&quot; – acceptance testing for IO::Async::Loop subclasses</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::LoopTests;
   run_tests( 'IO::Async::Loop::Shiney', 'io' );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a collection of test functions for running acceptance tests on IO::Async::Loop subclasses. It is provided as a facility for authors of such subclasses to ensure that the code conforms to the Loop API required by IO::Async.</p> <h2>TIMING</h2>
<p>Certain tests require the use of timers or timed delays. Normally these are counted in units of seconds. By setting the environment variable &quot;TEST_QUICK_TIMERS&quot; to some true value, these timers run 10 times quicker, being measured in units of 0.1 seconds instead. This value may be useful when running the tests interactively, to avoid them taking too long. The slower timers are preferred on automated smoke-testing machines, to help guard against false negatives reported simply because of scheduling delays or high system load while testing.</p>

<pre>   $ TEST_QUICK_TIMERS=1 ./Build test
</pre> <h2>FUNCTIONS</h2> <h3>run_tests</h3>
<pre>   run_tests( $class, @tests );
</pre>
<p>Runs a test or collection of tests against the loop subclass given. The class being tested is loaded by this function; the containing script does not need to &quot;require&quot; or &quot;use&quot; it first.</p>
<p>This function runs &quot;plan&quot; to output its expected test count; the containing script should not do this.</p> <h2>TEST SUITES</h2>
<p>The following test suite names exist, to be passed as a name in the @tests argument to &quot;run_tests&quot;:</p> <h3>io</h3>
<p>Tests the Loop's ability to watch filehandles for IO readiness</p> <h3>timer</h3>
<p>Tests the Loop's ability to handle timer events</p> <h3>signal</h3>
<p>Tests the Loop's ability to watch POSIX signals</p> <h3>idle</h3>
<p>Tests the Loop's support for idle handlers</p> <h3>process</h3>
<p>Tests the Loop's support for watching child processes by PID</p>
<p>(Previously called &quot;child&quot;)</p> <h3>control</h3>
<p>Tests that the &quot;run&quot;, &quot;stop&quot;, &quot;loop_once&quot; and &quot;loop_forever&quot; methods behave correctly</p> <h3>metrics</h3>
<p>Tests that metrics are generated appropriately using Metrics::Any.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
