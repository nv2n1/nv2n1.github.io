---
title: "cgreen-runner(1)"
name: "cgreen-runner"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgreen-runner/"
description: "cgreen-runner – an auto-discovering runner for the Cgreen unittest and mocking framework"
---

<p>cgreen-runner – an auto-discovering runner for the Cgreen unittest and mocking framework</p>

 <h2>SYNOPSIS</h2>
<pre><code>cgreen-runner [--colour] [--xml prefix] [--suite name] [--verbose] [--no-run] [--help] ( LIBRARY [test] )+</code></pre><h2>DESCRIPTION</h2>
<p><b>Cgreen</b> is a framework for creating and running compact and easy-to-read unittests for C and/or C++. After compiling your tests and linking them together with the code/class/subject under test (CUT/SUT) into a shared dynamically loadable <i>LIBRARY</i> you can auto-discover and run all tests using the <b>cgreen-runner</b> without having to manually add each and every test that you write to a suite programmatically.</p>
<p>This makes the TDD cycle even faster and less error-prone, one less thing to remember.</p>

 <h3>Usage:</h3>
<p>Discover and run all, or a single named, cgreen test(s) from one or multiple dynamically loadable library.</p>
<p>A single test can be run using the form [&lt;context&gt;:]&lt;name&gt; where &lt;context&gt; can be omitted if there is no context.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--colours/colors</b></dt> 
<dd>Use colours to emphasis result (requires ANSI-capable terminal)  </dd> 
<dt><b>-x</b>, <b>--xml</b> <b><i>prefix</i></b></dt> 
<dd>Instead of messages on stdout, write results into one XML-file per suite, compatible with Hudson/Jenkins CI. The filename(s) will be '<i>prefix</i>-&lt;suite&gt;.xml'  </dd> 
<dt><b>-s, --suite </b><i>name</i></dt> 
<dd>Give the top level suite <i>name</i> instead of the name in the <i>LIBRARY</i>.  </dd> 
<dt><b>-n, --no-run</b></dt> 
<dd>Don't run the tests.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Show progress information during run.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version information and exit.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print some usage information and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgreen(5)</p>

<p>The full documentation for <b>cgreen-runner</b> and <b>the Cgreen framework</b> is in the <b>Cgreen</b> manual available at <a href="https://github.com/cgreen-devs/cgreen">GitHub</a>.</p>
