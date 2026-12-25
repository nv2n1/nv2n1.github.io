---
title: "tcl_gethostname(3)"
name: "tcl_gethostname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_gethostname/"
description: "Tcl_GetHostName – get the name of the local host"
---

<p>Tcl_GetHostName – get the name of the local host</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
const char *
Tcl_GetHostName()</code></pre><h2>DESCRIPTION</h2>
<p><b>Tcl_GetHostName</b> is a utility procedure used by some of the Tcl commands. It returns a pointer to a string containing the name for the current machine, or an empty string if the name cannot be determined. The string is statically allocated, and the caller must not modify of free it.</p> <h2>KEYWORDS</h2>
<p>hostname</p>
