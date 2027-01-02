---
title: "pudb3(1)"
name: "pudb3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pudb3/"
description: "pudb – full-screen, console-based Python3 debugger"
---

<p>pudb – full-screen, console-based Python3 debugger</p> <h2>SYNOPSIS</h2>
<pre><code>pudb [options] script-to-run [script-arguments]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pudb</b> command.</p>
<p>PuDB is a full-screen, console-based visual debugger for Python.</p>
<p>Its goal is to provide all the niceties of modern GUI-based debuggers in a more lightweight and keyboard-friendly package. PuDB allows you to debug code right where you write and test it -- in a terminal. If you've worked with the excellent (but nowadays ancient) DOS-based Turbo Pascal or C tools, PuDB's UI might look familiar.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c, --continue</b></dt> 
<dd>Let the script run until an exception occurs or a breakpoint is hit.</dd> 
<dt><b>-s, --steal-output</b></dt> 
 
<dt><b>-m, --module</b></dt> 
<dd>Debug as module or package instead of as a script.</dd> 
<dt><b>--pre-run=</b><i>COMMAND</i></dt> 
<dd>run <i>COMMAND</i> before each program run</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>PuDB was written by Andreas Kloeckner &lt;inform@tiker.net&gt;.</p>
<p>This manual page was written by David Paleino &lt;dapal@debian.org&gt;, for the Debian project (and may be used by others).</p>
