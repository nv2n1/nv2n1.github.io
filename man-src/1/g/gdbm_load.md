---

title: "gdbm_load(1)"
name: "gdbm_load"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbm_load/"
description: "gdbm_load – re-create a GDBM database from a dump file."
---

<p> gdbm_load &#8211; re-create a GDBM database from a dump file.</p>
<h2>SYNOPSIS</h2>
<p> <code>gdbm_load</code> [<code>-Mnr</code>] [<code>-b</code> <i>NUM</i>] [<code>-c</code> <i>NUM]<br/>
&nbsp;[</i><code>-m</code>&nbsp;<i>MODE</i>]&nbsp;[<code>-u</code>&nbsp;<i>NAME</i>|<i>UID</i>[:<i>NAME</i>|<i>GID</i>]]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;[<code>--block-size</code>=<i>NUM</i>]&nbsp;[<code>--cache-size</code>=<i>NUM</i>]&nbsp;[<code>--mmap</code>=<i>NUM</i>]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;[<code>--mode</code>=<i>MODE</i>]&nbsp;[<code>--no-meta</code>]&nbsp;[<code>--replace</code>]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;[<code>--user</code>=<i>NAME</i>|<i>UID</i>[:<i>NAME</i>|<i>GID</i>]]&nbsp;<i>FILE</i>&nbsp;[<i>DB_FILE</i>] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> </p>
<p> <code>gdbm_load</code> [<code>-Vh</code>] [<code>--help</code>] [<code>--usage</code>] [<code>--version</code>]</p>
<h2>DESCRIPTION</h2>
<p> Create a <code>gdbm</code> database file <i>DB_FILE</i> from the dump file <i>FILE</i>. If the <i>FILE</i> argument is not supplied, output the created database to the standard error. </p>
<p> If the input file is in ASCII dump format, the mode and ownership of the created database are restored from the information in the dump. This can be overridden using the command line options (see below).</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-b</code>, <code>--block-size</code>=<i>NUM</i></dt>
<dd> Sets block size.</dd>
<dt><code>-c</code>, <code>--cache-size</code>=<i>NUM</i></dt>
<dd> Sets cache size.</dd>
<dt><code>-M</code>, <code>--mmap</code></dt>
<dd> Use memory mapping.</dd>
<dt><code>-m</code>, <code>--mode</code>=<i>MODE</i></dt>
<dd> Set database file mode (octal number).</dd>
<dt><code>-n</code>, <code>--no-meta</code></dt>
<dd> Do not attempt to restore database meta-data (mode and ownership).</dd>
<dt><code>-r</code>, <code>--replace</code></dt>
<dd> If the database exists, replace records in it.</dd>
<dt><code>-u</code>, <code>--user</code>=<i>NAME</i>|<i>UID</i>[:<i>NAME</i>|<i>GID</i>]</dt>
<dd> Set file ownership.</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Print a short usage summary.</dd>
<dt><code>--usage</code></dt>
<dd> Print a list of available options.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print program version</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gdbm_dump/">gdbm_dump</a></code>(1), <code><a href="/docs/linux/man/1-gdbmtool/">gdbmtool</a></code>(1), <code><a href="/docs/linux/man/3-gdbm/">gdbm</a></code>(3). </p>
<p> For a detailed description of <code>gdbm_load</code> and other <code>gdbm</code> utilities, refer to the <code>GDBM Manual</code> available in Texinfo format. To access it, run: </p>
<p>&nbsp;&nbsp;<code>info gdbm</code> </p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;bug-gdbm [at] gnu.org&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2013 Free Software Foundation, Inc<br/>
 License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. </p>
