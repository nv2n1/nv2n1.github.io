---

title: "dpmgr(1)"
name: "dpmgr"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpmgr/"
description: "dpmgr – administration utility for QDBM Depot"
---

<p>dpmgr – administration utility for QDBM Depot</p> <h2>SYNOPSIS</h2>
<pre><code>dpmgr create [-s] [-bnum num] name
dpmgr put [-kx|-ki] [-vx|-vi|-vf] [-keep|-cat] [-na] name key val
dpmgr out [-kx|-ki] name key
dpmgr get [-nl] [-kx|-ki] [-start num] [-max num] [-ox] [-n] name key
dpmgr list [-nl] [-k|-v] [-ox] name
dpmgr optimize [-bnum num] [-na] name
dpmgr inform [-nl] name
dpmgr remove name
dpmgr repair name
dpmgr exportdb name file
dpmgr importdb name file
dpmgr snaffle [-kx|-ki] [-ox] [-n] name key
dpmgr version</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dpmgr</b> commands.</p>
<p><b>dpmgr</b> is a utility for debugging Depot and its applications. It features editing and checking of a database. It can be used for database applications with shell scripts. This command is used in the above format. <i>name</i> specifies a database name. <i>key</i> specifies the key of a record. <i>val</i> specifies the value of a record.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#depotcli.</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>make the file sparse.</dd> 
<dt><b>-bnum </b><i>num</i></dt> 
<dd>specify the number of the elements of the bucket array.</dd> 
<dt><b>-kx</b></dt> 
<dd>treat <i>key</i> as a binary expression of hexadecimal notation.</dd> 
<dt><b>-ki</b></dt> 
<dd>treat <i>key</i> as an integer expression of decimal notation.</dd> 
<dt><b>-vx</b></dt> 
<dd>treat <i>val</i> as a binary expression of hexadecimal notation.</dd> 
<dt><b>-vi</b></dt> 
<dd>treat <i>val</i> as an integer expression of decimal notation.</dd> 
<dt><b>-vf</b></dt> 
<dd>read the value from a file specified with <i>val</i>.</dd> 
<dt><b>-keep</b></dt> 
<dd>specify the storing mode for `DP_DKEEP'.</dd> 
<dt><b>-cat</b></dt> 
<dd>specify the storing mode for `DP_DCAT'.</dd> 
<dt><b>-na</b></dt> 
<dd>do not set alignment.</dd> 
<dt><b>-nl</b></dt> 
<dd>open the database without file locking.</dd> 
<dt><b>-start</b></dt> 
<dd>specify the beginning offset of a value to fetch.</dd> 
<dt><b>-max</b></dt> 
<dd>specify the max size of a value to fetch.</dd> 
<dt><b>-ox</b></dt> 
<dd>treat the output as a binary expression of hexadecimal notation.</dd> 
<dt><b>-n</b></dt> 
<dd>do not output the tailing newline.</dd> 
<dt><b>-k</b></dt> 
<dd>output keys only.</dd> 
<dt><b>-v</b></dt> 
<dd>output values only.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b><a href="/docs/linux/man/1-dptsv/">dptsv</a></b>(1), <b>dpopen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
