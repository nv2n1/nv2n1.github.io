---
title: "App::Prove::State::Result(3)"
name: "app-prove-state-result"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove-state-result/"
description: "App::Prove::State::Result – Individual test suite results."
---

<p>App::Prove::State::Result – Individual test suite results.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>The &quot;prove&quot; command supports a &quot;--state&quot; option that instructs it to store persistent state across runs. This module encapsulates the results for a single test suite run.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Re-run failed tests
    $ prove --state=failed,save -rbv</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>    my $result = App::Prove::State::Result-&gt;new({
        generation =&gt; $generation,
        tests      =&gt; \%tests,
    });
</pre>
<p>Returns a new &quot;App::Prove::State::Result&quot; instance.</p> <h3>&quot;state_version&quot;</h3>
<p>Returns the current version of state storage.</p> <h3>&quot;test_class&quot;</h3>
<p>Returns the name of the class used for tracking individual tests. This class should either subclass from &quot;App::Prove::State::Result::Test&quot; or provide an identical interface.</p>
<p><i>&quot;generation&quot;</i><i></i></p>
<p>Getter/setter for the &quot;generation&quot; of the test suite run. The first generation is 1 (one) and subsequent generations are 2, 3, etc.</p>
<p><i>&quot;last_run_time&quot;</i><i></i></p>
<p>Getter/setter for the time of the test suite run.</p>
<p><i>&quot;tests&quot;</i><i></i></p>
<p>Returns the tests for a given generation. This is a hashref or a hash, depending on context called. The keys to the hash are the individual test names and the value is a hashref with various interesting values. Each k/v pair might resemble something like this:</p>

<pre> 't/foo.t' =&gt; {
    elapsed        =&gt; '0.0428488254547119',
    gen            =&gt; '7',
    last_pass_time =&gt; '1219328376.07815',
    last_result    =&gt; '0',
    last_run_time  =&gt; '1219328376.07815',
    last_todo      =&gt; '0',
    mtime          =&gt; '1191708862',
    seq            =&gt; '192',
    total_passes   =&gt; '6',
  }
</pre>
<p><i>&quot;test&quot;</i><i></i></p>

<pre> my $test = $result-&gt;test('t/customer/create.t');
</pre>
<p>Returns an individual &quot;App::Prove::State::Result::Test&quot; instance for the given test name (usually the filename). Will return a new &quot;App::Prove::State::Result::Test&quot; instance if the name is not found.</p>
<p><i>&quot;test_names&quot;</i><i></i></p>
<p>Returns an list of test names, sorted by run order.</p>
<p><i>&quot;remove&quot;</i><i></i></p>

<pre> $result-&gt;remove($test_name);            # remove the test
 my $test = $result-&gt;test($test_name);   # fatal error
</pre>
<p>Removes a given test from results. This is a no-op if the test name is not found.</p>
<p><i>&quot;num_tests&quot;</i><i></i></p>
<p>Returns the number of tests for a given test suite result.</p>
<p><i>&quot;raw&quot;</i><i></i></p>
<p>Returns a hashref of raw results, suitable for serialization by YAML.</p>
