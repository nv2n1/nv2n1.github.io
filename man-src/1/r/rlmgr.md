---

title: "rlmgr(1)"
name: "rlmgr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlmgr/"
description: "rlmgr – administration utility for QDBM Relic"
---

<p>rlmgr – administration utility for QDBM Relic</p> <h2>SYNOPSIS</h2>
<pre><code>rlmgr create name
rlmgr store [-kx] [-vx|-vf] [-insert] name key val
rlmgr delete [-kx] name key
rlmgr fetch [-kx] [-ox] [-n] name key
rlmgr list [-ox] name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>rlmgr</b> commands.</p>
<p><b>rlmgr</b> is a utility for debugging Relic and its applications. It features editing and checking of a database. It can be used for database applications with shell scripts. This command is used in the above format. <i>name</i> specifies a database name. <i>key</i> specifies the key of a record. <i>val</i> specifies the value of a record.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#reliccli.</p>
<dl> 
<dt><b>-kx</b></dt> 
<dd>treat <i>key</i> as a binary expression of hexadecimal notation.</dd> 
<dt><b>-vx</b></dt> 
<dd>treat <i>val</i> as a binary expression of hexadecimal notation.</dd> 
<dt><b>-vf</b></dt> 
<dd>read the value from a file specified with <i>val</i>.</dd> 
<dt><b>-insert</b></dt> 
<dd>specify the storing mode for `DBM_INSERT'.</dd> 
<dt><b>-ox</b></dt> 
<dd>treat the output as a binary expression of hexadecimal notation.</dd> 
<dt><b>-n</b></dt> 
<dd>do not output the tailing newline.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b>relic</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
