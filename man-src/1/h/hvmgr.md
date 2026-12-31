---

title: "hvmgr(1)"
name: "hvmgr"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hvmgr/"
description: "hvmgr – administration utility for QDBM Hovel"
---

<p>hvmgr – administration utility for QDBM Hovel</p> <h2>SYNOPSIS</h2>
<pre><code>hvmgr create [-qdbm bnum dnum ] [-s] name
hvmgr store [-qdbm] [-kx] [-vx|-vf] [-insert] name key val
hvmgr delete [-qdbm] [-kx] name key
hvmgr fetch [-qdbm] [-kx] [-ox] [-n] name key
hvmgr list [-qdbm] [-ox] name
hvmgr optimize [-qdbm] name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>hvmgr</b> commands.</p>
<p><b>hvmgr</b> is a utility for debugging Hovel and its applications. It features editing and checking of a database. It can be used for database applications with shell scripts. This command is used in the above format. <i>name</i> specifies a database name. <i>key</i> specifies the key of a record. <i>val</i> specifies the value of a record.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#hovelcli.</p>
<dl> 
<dt><b>-qdbm [</b><i>bnum</i><b> </b><i>dnum</i><b>]</b></dt> 
<dd>use `gdbm_open2' to open the database. <i>bnum</i> specifies the number of the elements of the bucket array. <i>dnum</i> specifies the number of division of the database.</dd> 
<dt><b>-s</b></dt> 
<dd>make the file sparse.</dd> 
<dt><b>-kx</b></dt> 
<dd>treat <i>key</i> as a binary expression of hexadecimal notation.</dd> 
<dt><b>-vx</b></dt> 
<dd>treat <i>val</i> as a binary expression of hexadecimal notation.</dd> 
<dt><b>-vf</b></dt> 
<dd>read the value from a file specified with <i>val</i>.</dd> 
<dt><b>-insert</b></dt> 
<dd>specify the storing mode for `GDBM_INSERT'.</dd> 
<dt><b>-ox</b></dt> 
<dd>treat the output as a binary expression of hexadecimal notation.</dd> 
<dt><b>-n</b></dt> 
<dd>do not output the trailing newline.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b>hovel</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
