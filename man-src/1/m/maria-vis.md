---
title: "maria-vis(1)"
name: "maria-vis"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maria-vis/"
description: "maria-vis – graph visualization script for maria"
---

<p>maria-vis – graph visualization script for maria</p> <h2>SYNOPSIS</h2>
<pre><code>maria-vis</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents brieﬂy the <b>maria-vis</b> command.</p>
<p><b>maria-vis</b> is a <b>lefty</b> script invoked by <b>maria</b> in order to visually present information to the user. The script reads commands and directives from standard input and may write <b>maria</b> query language commands to standard output. An end-of-file condition on standard input terminates the script. <br/> The script is built on top of the <b>dotty</b> script that is part of the GraphViz package. The commands prefixed with <b>visual</b> in <b>maria</b> issue two kinds of commands to this script: <i>new();</i> or <i>add();</i> followed by a newline character and a graph definition in the <b>dot</b> input language. The <i>new</i> function in the script displays the graph in a new window, while the <i>add</i> function copies information from the graph to the last modified graph.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1), <b><a href="/docs/linux/man/1-dotty/">dotty</a></b>(1), <b><a href="/docs/linux/man/1-lefty/">lefty</a></b>(1), <b>maria</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Marko Mäkelä &lt;msmakela@tcs.hut.fi&gt;. The <b>maria-vis</b> script and the visualization option were designed and implemented by <b>Marko Mäkelä.</b> Please see the copyright file in <i>/usr/share/doc/maria</i> for details.</p>
