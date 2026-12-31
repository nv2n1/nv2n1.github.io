---

title: "gdbm_load(1)"
name: "gdbm_load"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbm_load/"
description: "gdbm_load – re-create a GDBM database from a dump file."
---

<p>gdbm_load – re-create a GDBM database from a dump file.</p> <h2>SYNOPSIS</h2>
<p>gdbm_load [-MUnr] [-b NUM] [-c NUM] [-m MODE] [-u NAME|UID[:NAME|GID]] [--block-size=NUM] [--cache-size=NUM] [--mmap=NUM] [--mode=MODE] [--no-meta] [--replace] [--update] [--user=NAME|UID[:NAME|GID]] FILE [DB_FILE]</p><p>gdbm_load [-Vh] [--help] [--usage] [--version]</p><h2>DESCRIPTION</h2>
<p>Create a <b>gdbm</b> database file <i>DB_FILE</i> from the dump file <i>FILE</i>. If the <i>FILE</i> argument is not supplied, output the created database to the standard error.</p>
<p>If the input file is in ASCII dump format, the mode and ownership of the created database are restored from the information in the dump. This can be overridden using the command line options (see below).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--block-size</b>=<i>NUM</i></dt> 
<dd>Sets block size.</dd> 
<dt><b>-c</b>, <b>--cache-size</b>=<i>NUM</i></dt> 
<dd>Sets cache size.</dd> 
<dt><b>-M</b>, <b>--mmap</b></dt> 
<dd>Use memory mapping.</dd> 
<dt><b>-m</b>, <b>--mode</b>=<i>MODE</i></dt> 
<dd>Set database file mode (octal number).</dd> 
<dt><b>-n</b>, <b>--no-meta</b></dt> 
<dd>Do not attempt to restore database meta-data (mode and ownership).</dd> 
<dt><b>-r</b>, <b>--replace</b></dt> 
<dd>Replace existing keys. This must be used together with the <b>-U</b> (<b>--update</b>) option.</dd> 
<dt><b>-U</b>, <b>--update</b></dt> 
<dd>Update an existing database. Key/value pairs from the dump file will be added to that database, without removing the existing keys. To overwrite keys that are duplicated in the dump file, use the <b>--replace</b> option.</dd>
<dd>If the database does not exist, it will be created.</dd></dl>
<dl> 
<dt><b>-u</b>, <b>--user</b>=<i>NAME</i>|<i>UID</i>[:<i>NAME</i>|<i>GID</i>]</dt> 
<dd>Set file ownership.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short usage summary.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a list of available options.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdbm_dump/">gdbm_dump</a></b>(1), <b><a href="/docs/linux/man/1-gdbmtool/">gdbmtool</a></b>(1), <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3).</p>
<p>For a detailed description of <b>gdbm_load</b> and other <b>gdbm</b> utilities, refer to the <b>GDBM Manual</b> available in Texinfo format. To access it, run:</p>

<p><b>info gdbm</b></p>
<p>The documentation is also available online at</p>

<p><b>https://www.gnu.org/software/gdbm/manual</b></p>
<p>Should any discrepancies occur between this manpage and the <b>GDBM Manual</b>, the later shall be considered the authoritative source.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gdbm@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2025 Free Software Foundation, Inc <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
