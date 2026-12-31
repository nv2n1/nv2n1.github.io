---
title: "gdbm_dump(1)"
name: "gdbm_dump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbm_dump/"
description: "gdbm_dump – dump a GDBM database to a file"
---

<p>gdbm_dump – dump a GDBM database to a file</p> <h2>SYNOPSIS</h2>
<p>gdbm_dump [-H FMT] [--format=FMT] DB_FILE [FILE]</p><p>gdbm_dump [-Vh] [--help] [--usage] [--version]</p><h2>DESCRIPTION</h2>
<p>The <b>gdbm_dump</b> utility creates a dump of the specified <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3) database file. The name for the output dump file is supplied by the second argument (<i>FILE</i>). If not specified, the output goes to the standard error.</p>
<p>The created dump can be given as argument to the <b><a href="/docs/linux/man/1-gdbm_load/">gdbm_load</a></b>(1) utility in order to re-create an exact copy of the <i>DB_FILE</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Select dump format. The value <b>binary</b> (or <b>0</b>) instructs <b>gdbm_dump</b> to produce a binary dump, compatible with earlier <b>gdbm</b> versions (up to version 1.9). The value <b>ascii</b> (or <b>1</b>) instructs it to create an ASCII dump (this is the default). The latter is preferred because, apart from the actual data, it also contains meta-information which will allow <b><a href="/docs/linux/man/1-gdbm_load/">gdbm_load</a></b>(1) to recreate an exact copy of the file.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short usage summary.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a list of available options.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdbm_load/">gdbm_load</a></b>(1), <b><a href="/docs/linux/man/1-gdbmtool/">gdbmtool</a></b>(1), <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3).</p>
<p>For a detailed description of <b>gdbm_dump</b> and other <b>gdbm</b> utilities, refer to the <b>GDBM Manual</b> available in Texinfo format. To access it, run:</p>

<p><b>info gdbm</b></p>
<p>The documentation is also available online at</p>

<p><b>https://www.gnu.org/software/gdbm/manual</b></p>
<p>Should any discrepancies occur between this manpage and the <b>GDBM Manual</b>, the later shall be considered the authoritative source.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gdbm@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2025 Free Software Foundation, Inc <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
