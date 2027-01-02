---
title: "em.py(1)"
name: "em-py"
section: "1"
letter: "e"
url: "/docs/linux/man/1-em-py/"
description: "empy – A powerful and robust templating system for Python"
---

<p>empy – A powerful and robust templating system for Python</p> <h2>SYNOPSIS</h2>
<pre><code>empy [options] [&lt;filename, or '-' for stdin&gt; [&lt;argument&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>empy</b> command.</p>
<p><b>EmPy</b> is a system for embedding Python expressions and statements in template text; it takes an EmPy source file, processes it, and produces output. This is accomplished via expansions, which are special signals to the EmPy system and are set off by a special prefix (by default the at sign, @).</p>
<dl> 
<dt>EmPy can expand arbitrary Python expressions and statements in this way, as well as a variety of special forms. Textual data not explicitly delimited in this way is sent unaffected to the output, allowing Python to be used in effect as a markup language. Also supported are callbacks via hooks, recording and playback via diversions, and dynamic, chainable filters. The system is highly configurable via command line options and embedded commands.</dt> 

</dl> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-python/">python</a></b>(1).</p> <h2>AUTHOR</h2>
<p>EmPy was written by Erik Max Francis &lt;software@alcyone.com&gt;.</p>
<p>This manual page was written by Ana Beatriz Guerrero Lopez, for the Debian project (but may be used by others).</p>
