---
title: "bpf-gdbinit(5)"
name: "bpf-gdbinit"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bpf-gdbinit/"
description: "gdbinit – GDB initialization scripts"
---

<p>gdbinit – GDB initialization scripts</p> <h2>SYNOPSIS</h2>
<p>~/.config/gdb/gdbinit</p><p>~/.gdbinit</p><p>./.gdbinit</p><h2>DESCRIPTION</h2>
<p>These files contain GDB commands to automatically execute during GDB startup. The lines of contents are canned sequences of commands, described in the GDB manual in node &quot;Sequences&quot; -- shell command &quot;info -f gdb -n Sequences&quot;.</p>
<p>Please read more in the GDB manual in node &quot;Startup&quot; -- shell command &quot;info -f gdb -n Startup&quot;.</p>
<dl> 
<dt><b>(not enabled with </b><b>&quot;--with-system-gdbinit&quot;</b><b> during compilation)</b></dt> 
<dd>System-wide initialization file. It is executed unless user specified GDB option &quot;-nx&quot; or &quot;-n&quot;. See more in the GDB manual in node &quot;System-wide configuration&quot; -- shell command &quot;info -f gdb -n 'System-wide configuration'&quot;.</dd> 
<dt><b>(not enabled with </b><b>&quot;--with-system-gdbinit-dir&quot;</b><b> during compilation)</b></dt> 
<dd>System-wide initialization directory. All files in this directory are executed on startup unless user specified GDB option &quot;-nx&quot; or &quot;-n&quot;, as long as they have a recognized file extension. See more in the GDB manual in node &quot;System-wide configuration&quot; -- shell command &quot;info -f gdb -n 'System-wide configuration'&quot;.</dd> 
<dt><b><i>~/.config/gdb/gdbinit</i></b><b> or </b><b><i>~/.gdbinit</i></b><b></b></dt> 
<dd>User initialization file. It is executed unless user specified GDB options &quot;-nx&quot;, &quot;-n&quot; or &quot;-nh&quot;.</dd> 
<dt><b><i>.gdbinit</i></b><b></b></dt> 
<dd>Initialization file for current directory. It may need to be enabled with GDB security command &quot;set auto-load local-gdbinit&quot;. See more in the GDB manual in node &quot;Init File in the Current Directory&quot; -- shell command &quot;info -f gdb -n 'Init File in the Current Directory'&quot;.</dd>
</dl>   <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), &quot;info -f gdb -n Startup&quot;</p>
<p>The full documentation for GDB is maintained as a Texinfo manual. If the &quot;info&quot; and &quot;gdb&quot; programs and GDB's Texinfo documentation are properly installed at your site, the command</p>

<pre>        info gdb
</pre>
<p>should give you access to the complete manual.</p>
<p><i>Using GDB: A Guide to the GNU Source-Level Debugger</i>, Richard M. Stallman and Roland H. Pesch, July 1991.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1988-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;Free Software&quot; and &quot;Free Software Needs Free Documentation&quot;, with the Front-Cover Texts being &quot;A GNU Manual,&quot; and with the Back-Cover Texts as in (a) below.</p>
<p>(a) The FSF's Back-Cover Text is: &quot;You are free to copy and modify this GNU Manual. Buying copies from GNU Press supports the FSF in developing GNU and promoting software freedom.&quot;</p>
