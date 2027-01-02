---
title: "cgreen-debug(1)"
name: "cgreen-debug"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgreen-debug/"
description: "cgreen-debug – start cgreen-runner under a debugger and break at a specific test"
---

<p>cgreen-debug – start cgreen-runner under a debugger and break at a specific test</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgreen-debug [OPTION...] LIBRARY TEST</code></pre><h2>DESCRIPTION</h2>
<p><b>cgreen-debug</b> is a script to start cgreen-runner under a debugger (primarily gdb), load a <i>LIBRARY</i> and break on a named <i>TEST</i>. Where <i>LIBRARY</i> is a filename of the shared library of Cgreen tests, usually .so, .dll or .dylib, depending on your platform. <i>TEST</i> is the name of a test in that library in the format &lt;context&gt;:&lt;test_name&gt;.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print some usage information and exit.  </dd> 
<dt><b>-d, --debugger debugger</b></dt> 
<dd>Instead of default (gdb) use <i>debugger</i> as the debugger. Allowed values are &quot;gdb&quot;, &quot;cgdb&quot;, &quot;lldb&quot;.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgreen(5) cgreen-runner(1)</p>

<p>The full documentation for <b>cgreen-debug</b> and <b>the Cgreen framework</b> is in the <b>Cgreen</b> manual available at <a href="https://cgreen-devs.github.io/">GitHub</a>.</p>
