---
title: "App::Prove::State(3)"
name: "app-prove-state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove-state/"
description: "App::Prove::State – State storage for the \"prove\" command."
---

<p>App::Prove::State – State storage for the &quot;prove&quot; command.</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>DESCRIPTION</h2>
<p>The &quot;prove&quot; command supports a &quot;--state&quot; option that instructs it to store persistent state across runs. This module implements that state and the operations that may be performed on it.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Re-run failed tests
    $ prove --state=failed,save -rbv</code></pre><h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Accepts a hashref with the following key/value pairs:</p>
<ul> <li>&quot;store&quot; <p>The filename of the data store holding the data that App::Prove::State reads.</p> </li> <li>&quot;extensions&quot; (optional) <p>The test name extensions. Defaults to &quot;.t&quot;.</p> </li> <li>&quot;result_class&quot; (optional) <p>The name of the &quot;result_class&quot;. Defaults to &quot;App::Prove::State::Result&quot;.</p> </li>
</ul> <h3>&quot;result_class&quot;</h3>
<p>Getter/setter for the name of the class used for tracking test results. This class should either subclass from &quot;App::Prove::State::Result&quot; or provide an identical interface.</p> <h3>&quot;extensions&quot;</h3>
<p>Get or set the list of extensions that files must have in order to be considered tests. Defaults to ['.t'].</p> <h3>&quot;results&quot;</h3>
<p>Get the results of the last test run. Returns a result_class() instance.</p> <h3>&quot;commit&quot;</h3>
<p>Save the test results. Should be called after all tests have run.</p> <h3>Instance Methods</h3>
<p><i>&quot;apply_switch&quot;</i><i></i></p>

<pre> $self-&gt;apply_switch('failed,save');
</pre>
<p>Apply a list of switch options to the state, updating the internal object state as a result. Nothing is returned.</p>
<p>Diagnostics: <br/> - &quot;Illegal state option: %s&quot;</p>
<dl> 
<dt>&quot;last&quot;</dt> 
<dd>Run in the same order as last time</dd> 
<dt>&quot;failed&quot;</dt> 
<dd>Run only the failed tests from last time</dd> 
<dt>&quot;passed&quot;</dt> 
<dd>Run only the passed tests from last time</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Run all tests in normal order</dd> 
<dt>&quot;hot&quot;</dt> 
<dd>Run the tests that most recently failed first</dd> 
<dt>&quot;todo&quot;</dt> 
<dd>Run the tests ordered by number of todos.</dd> 
<dt>&quot;slow&quot;</dt> 
<dd>Run the tests in slowest to fastest order.</dd> 
<dt>&quot;fast&quot;</dt> 
<dd>Run test tests in fastest to slowest order.</dd> 
<dt>&quot;new&quot;</dt> 
<dd>Run the tests in newest to oldest order.</dd> 
<dt>&quot;old&quot;</dt> 
<dd>Run the tests in oldest to newest order.</dd> 
<dt>&quot;save&quot;</dt> 
<dd>Save the state on exit.</dd>
</dl>
<p><i>&quot;get_tests&quot;</i><i></i></p>
<p>Given a list of args get the names of tests that should run</p>
<p><i>&quot;observe_test&quot;</i><i></i></p>
<p>Store the results of a test.</p>
<p><i>&quot;save&quot;</i><i></i></p>
<p>Write the state to a file.</p>
<p><i>&quot;load&quot;</i><i></i></p>
<p>Load the state from a file</p>
