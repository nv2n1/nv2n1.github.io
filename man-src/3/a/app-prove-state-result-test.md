---
title: "App::Prove::State::Result::Test(3)"
name: "app-prove-state-result-test"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove-state-result-test/"
description: "App::Prove::State::Result::Test – Individual test results."
---

<p>App::Prove::State::Result::Test – Individual test results.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>The &quot;prove&quot; command supports a &quot;--state&quot; option that instructs it to store persistent state across runs. This module encapsulates the results for a single test.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Re-run failed tests
    $ prove --state=failed,save -rbv</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p> <h3>Instance Methods</h3>
<p><i>&quot;name&quot;</i><i></i></p>
<p>The name of the test. Usually a filename.</p>
<p><i>&quot;elapsed&quot;</i><i></i></p>
<p>The total elapsed times the test took to run, in seconds from the epoch..</p>
<p><i>&quot;generation&quot;</i><i></i></p>
<p>The number for the &quot;generation&quot; of the test run. The first generation is 1 (one) and subsequent generations are 2, 3, etc.</p>
<p><i>&quot;last_pass_time&quot;</i><i></i></p>
<p>The last time the test program passed, in seconds from the epoch.</p>
<p>Returns &quot;undef&quot; if the program has never passed.</p>
<p><i>&quot;last_fail_time&quot;</i><i></i></p>
<p>The last time the test suite failed, in seconds from the epoch.</p>
<p>Returns &quot;undef&quot; if the program has never failed.</p>
<p><i>&quot;mtime&quot;</i><i></i></p>
<p>Returns the mtime of the test, in seconds from the epoch.</p>
<p><i>&quot;raw&quot;</i><i></i></p>
<p>Returns a hashref of raw test data, suitable for serialization by YAML.</p>
<p><i>&quot;result&quot;</i><i></i></p>
<p>Currently, whether or not the test suite passed with no 'problems' (such as TODO passed).</p>
<p><i>&quot;run_time&quot;</i><i></i></p>
<p>The total time it took for the test to run, in seconds. If &quot;Time::HiRes&quot; is available, it will have finer granularity.</p>
<p><i>&quot;num_todo&quot;</i><i></i></p>
<p>The number of tests with TODO directives.</p>
<p><i>&quot;sequence&quot;</i><i></i></p>
<p>The order in which this test was run for the given test suite result.</p>
<p><i>&quot;total_passes&quot;</i><i></i></p>
<p>The number of times the test has passed.</p>
<p><i>&quot;total_failures&quot;</i><i></i></p>
<p>The number of times the test has failed.</p>
<p><i>&quot;parser&quot;</i><i></i></p>
<p>The underlying parser object. This is useful if you need the full information for the test program.</p>
