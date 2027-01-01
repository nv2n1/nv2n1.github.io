---
title: "Lintian::Tutorial::TestSuite(3)"
name: "lintian-tutorial-testsuite"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-tutorial-testsuite/"
description: "Lintian::Tutorial::TestSuite – Quick intro to running the Lintian testsuite"
---

<p>Lintian::Tutorial::TestSuite -- Quick intro to running the Lintian testsuite</p> <h2>SYNOPSIS</h2>
<p>Warning: This document may be out of date.</p><p>This guide will quickly introduce you to running the Lintian test suite and some tricks. The Lintian test suite is fairly large and accordingly it can take a substantial amount of time to run. To speed up development, there are various options to limit the tests to run.</p><p>If you are looking for a guide on how to write tests, please consult Lintian::Tutorial::WritingTests.</p><h2>DESCRIPTION</h2>
<p>The Lintian test suite is an extensive collection of various test cases. The test suite is divided into 4 &quot;sub-suites&quot;. The majority of tests are currently located in the &quot;tests&quot; sub-suite.</p>
<p>To run the full suite:</p>

<pre> $ rm -rf debian/test-out; private/build-test-packages; private/runtests
</pre>
<p>While writing a new tag (or check) you probably only want to run a particular (subset of the) test(s). See &quot;Running a subset of the tests&quot; for the available options.</p> <h3>Running a subset of the tests</h3>
<p>First, you have to build the test packages with:</p>

<pre> $ rm -rf debian/test-out; private/build-test-packages;
</pre>
<p>Then, the following options are available:</p>
<dl> 
<dt>Running a single test</dt> 
<dd>To run a single test by its name, use:  <pre> $ private/runtests --onlyrun=test:$name
    </pre> </dd> 
<dt>Running all tests for a check</dt> 
<dd>To run all tests for a given check, use:  <pre> $ private/runtests --onlyrun=check:$name
    </pre> <p>$check must be the name of a check (it will test for checks/$check.desc) or &quot;legacy&quot;. This will run all tests that start with &quot;$check-&quot;.</p> </dd> 
<dt>Running all tests designed for a specific tag</dt> 
<dd>To run all tests that have a &quot;Test-For&quot; or a &quot;Test-Against&quot; for a given tag, use:  <pre> $ private/runtests --onlyrun=tag:$name
    </pre> </dd>
</dl> <h3>Running tests under coverage</h3>
<p>This feature is currently untested.</p>
<p>It is possible to run most of the tests under Devel::Cover. This is done by passing <i>--coverage</i> to <i>private/runtests</i>. Example:</p>

<pre>  $ private/runtests --coverage --dump-logs -j1 -k t debian/test-out
</pre>
<p>Please note that Devel::Cover does not seem to handle multiple threads too well. You may see spurious warnings/errors if you run the tests with 2 or more active worker threads.</p>
<p><b>Caveat</b> 1: Coverage for collections (i.e. programs in <i>collection/</i>) does not seem to work at the moment. Therefore, they often end up with (next to) zero coverage in the generated reports.</p>
<p><b>Caveat</b> 2: Devel::Cover sometimes changes the output of Lintian or tools called by Lintian. Obviously, this leads to test failures. Therefore, you may see weird test failures (or warnings) when running under coverage.</p>
<p><i>Collecting the coverage you want in a reasonable time</i></p>
<p>Collecting coverage is excruciatingly slow. This is not helped by the fact that it becomes unreliable when run under 2 or more threads.</p>
<p>Fortunately, Devel::Cover &quot;appends&quot; to its cover database. This allows you to &quot;slowly&quot; build up the coverage database over multiple runs. Example:</p>

<pre>  $ private/runtests --coverage --dump-logs -j1 -k t debian/test-out suite:scripts
  $ private/runtests --coverage --dump-logs -j1 -k t debian/test-out suite:debs
  $ private/runtests --coverage --dump-logs -j1 -k t debian/test-out suite:source
  ...
</pre>
<p>Or:</p>

<pre>  $ private/runtests --coverage --dump-logs -j1 -k t debian/test-out $check
  $ private/runtests --coverage --dump-logs -j1 -k t debian/test-out legacy
</pre> <h2>SEE ALSO</h2>
<p>Lintian::Tutorial::WritingTests</p>
