---
title: "bpf-gstack(1)"
name: "bpf-gstack"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpf-gstack/"
description: "gstack – Print a stack trace of a running program"
---

<p>gstack – Print a stack trace of a running program</p> <h2>SYNOPSIS</h2>
<pre><code>gstack [-h | --help] [-v | --version] pid</code></pre><h2>DESCRIPTION</h2>
<p>Print a stack trace of a running program with process ID <i>pid</i>. If the process is multi-threaded, <b>gstack</b> outputs backtraces for every thread which exists in the process.</p>
<p>The script invokes GDB, attaches to the given process ID, prints the stack trace, and detaches from the process.</p>
<p><b>gstack</b> exits with non-zero status if &quot;gdb&quot; was unable to attach to the given process ID for any reason, such as a non-existent process ID or insufficient privileges to attach to the process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
<dd>List all options, with brief explanations.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Print version information and then exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>AWK</b></dt> 
<dd>Full file name for an Awk interpreter to use. If not set, <b>PATH</b> will be searched for an &quot;awk&quot; program.</dd> 
<dt><b>GDB</b></dt> 
<dd>Full file name for a GDB executable to use to generate stack backtraces. If not set, <b>PATH</b> will be searched for a &quot;gdb&quot; program.</dd> 
<dt><b>GDBARGS</b></dt> 
<dd>Optional arguments to be passed to the &quot;gdb&quot; program.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for GDB is maintained as a Texinfo manual. If the &quot;info&quot; and &quot;gdb&quot; programs and GDB's Texinfo documentation are properly installed at your site, the command</p>

<pre>        info gdb
</pre>
<p>should give you access to the complete manual.</p>
<p><i>Using GDB: A Guide to the GNU Source-Level Debugger</i>, Richard M. Stallman and Roland H. Pesch, July 1991.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1988-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;Free Software&quot; and &quot;Free Software Needs Free Documentation&quot;, with the Front-Cover Texts being &quot;A GNU Manual,&quot; and with the Back-Cover Texts as in (a) below.</p>
<p>(a) The FSF's Back-Cover Text is: &quot;You are free to copy and modify this GNU Manual. Buying copies from GNU Press supports the FSF in developing GNU and promoting software freedom.&quot;</p>
