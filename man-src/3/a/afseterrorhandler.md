---
title: "afseterrorhandler(3)"
name: "afseterrorhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afseterrorhandler/"
description: "afSetErrorHandler – install a custom error handling routine"
---

<p>afSetErrorHandler – install a custom error handling routine</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
AFerrfunc afSetErrorHandler (AFerrfunc errorFunction);</code></pre><h2>PARAMETERS</h2>
<p><i>errorFunction</i> is a pointer to an error handling function.</p> <h2>DESCRIPTION</h2>
<p>afSetErrorHandler allows the user to install an error handling function overriding the default function.</p> <h2>RETURN VALUE</h2>
<p>The value returned from afSetErrorHandler is a pointer to the previous error handling function.</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
