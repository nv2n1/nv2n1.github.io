---

title: "sotruss(1)"
name: "sotruss"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sotruss/"
description: "sotruss – trace shared library calls through PLT"
---

<p>sotruss – trace shared library calls through PLT</p> <h2>SYNOPSIS</h2>
<pre><code>sotruss [OPTION...] [--] EXECUTABLE [EXECUTABLE-OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sotruss</b> is a small wrapper around <b>ld.so</b> that runs the specified <i>executable</i> until it exits. It intercepts and produce a trace of the dynamic library calls which are called by the executed process via the Procedure Linkage Table (PLT). It outputs the caller, the calle and the parameters as each call is executed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--from</b> FROMLIST</dt> 
<dd>Trace calls from objects on FROMLIST.</dd> 
<dt><b>-T</b>, <b>--to</b> TOLIST</dt> 
<dd>Trace calls to objects on TOLIST.</dd> 
<dt><b>-e</b>, <b>--exit</b></dt> 
<dd>Also show exits from the function calls.</dd> 
<dt><b>-f</b>, <b>--follow</b></dt> 
<dd>Trace child processes as they are created by currently traced processes as a result of the <b><a href="/docs/linux/man/2-fork/">fork</a>(2)</b> system call.</dd> 
<dt><b>-o</b>, <b>--output</b> FILENAME</dt> 
<dd>Write output to FILENAME (or FILENAME. in case <b>-f</b> is also used) instead of standard error.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ld-so/">ld.so</a>(8).</b></p>
