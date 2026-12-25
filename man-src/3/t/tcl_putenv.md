---
title: "tcl_putenv(3)"
name: "tcl_putenv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_putenv/"
description: "Tcl_PutEnv – procedures to manipulate the environment"
---

<p>Tcl_PutEnv – procedures to manipulate the environment</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_PutEnv(assignment)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char <i>*assignment</i> (in)</dt> 
<dd>Info about environment variable in the format “<i>NAME</i><b>=</b><i>value</i>”. The <i>assignment</i> argument is in the system encoding.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_PutEnv</b> sets an environment variable. The information is passed in a single string of the form “<i>NAME</i><b>=</b><i>value</i>”. This procedure is intended to be a stand-in for the UNIX <b>putenv</b> system call. All Tcl-based applications using <b>putenv</b> should redefine it to <b>Tcl_PutEnv</b> so that they will interface properly to the Tcl runtime.</p> <h2>SEE ALSO</h2>
<p>env(3tcl)</p> <h2>KEYWORDS</h2>
<p>environment, variable</p>
