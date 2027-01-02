---
title: "xtensa-lx106-elf-ranlib(1)"
name: "xtensa-lx106-elf-ranlib"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtensa-lx106-elf-ranlib/"
description: "ranlib – generate an index to an archive"
---

<p>ranlib – generate an index to an archive</p> <h2>SYNOPSIS</h2>
<pre><code>ranlib [--plugin name] [-DhHvVt] archive</code></pre><h2>DESCRIPTION</h2>
<p><b>ranlib</b> generates an index to the contents of an archive and stores it in the archive. The index lists each symbol defined by a member of an archive that is a relocatable object file.</p>
<p>You may use <b>nm -s</b> or <b>nm --print-armap</b> to list this index.</p>
<p>An archive with such an index speeds up linking to the library and allows routines in the library to call each other without regard to their placement in the archive.</p>
<p>The GNU <b>ranlib</b> program is another form of GNU <b>ar</b>; running <b>ranlib</b> is completely equivalent to executing <b>ar -s</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>-H</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Show usage information for <b>ranlib</b>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number of <b>ranlib</b>.</dd> 
<dt><b>-D</b></dt> 
<dd>Operate in <i>deterministic</i> mode. The symbol map archive member's header will show zero for the UID, GID, and timestamp. When this option is used, multiple runs will produce identical output files. <p>If <i>binutils</i> was configured with <b>--enable-deterministic-archives</b>, then this mode is on by default. It can be disabled with the <b>-U</b> option, described below.</p> </dd> 
<dt><b>-t</b></dt> 
<dd>Update the timestamp of the symbol map of an archive.</dd> 
<dt><b>-U</b></dt> 
<dd>Do <i>not</i> operate in <i>deterministic</i> mode. This is the inverse of the <b>-D</b> option, above: the archive index will get actual UID, GID, timestamp, and file mode values. <p>If <i>binutils</i> was configured <i>without</i> <b>--enable-deterministic-archives</b>, then this mode is on by default.</p> </dd> 
<dt><b>@</b><i>file</i></dt> 
<dd>Read command-line options from <i>file</i>. The options read are inserted in place of the original @<i>file</i> option. If <i>file</i> does not exist, or cannot be read, then the option will be treated literally, and not removed. <p>Options in <i>file</i> are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The <i>file</i> may itself contain additional @<i>file</i> options; any such options will be processed recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ar/">ar</a></b>(1), <b><a href="/docs/linux/man/1-nm/">nm</a></b>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
