---

title: "crmgr(1)"
name: "crmgr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crmgr/"
description: "crmgr – administration utility for QDBM Curia"
---

<p>crmgr – administration utility for QDBM Curia</p> <h2>SYNOPSIS</h2>
<pre><code>crmgr create [-s] [-bnum num ] [-dnum num] name
crmgr put [-kx|-ki] [-vx|-vi|-vf] [-keep|-cat] [-lob] [-na] name key val
crmgr out [-kx|-ki] [-lob] name key
crmgr get [-nl] [-kx|-ki] [-start num] [-max num] [-ox] [-lob] [-n] name key
crmgr list [-nl] [-k|-v] [-ox] name
crmgr optimize [-bnum num] [-na] name
crmgr inform [-nl] name
crmgr remove name
crmgr repair name
crmgr exportdb name dir
crmgr importdb name dir
crmgr snaffle [-kx|-ki] [-ox] [-n] name key
crmgr version</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>crmgr</b> commands.</p>
<p><b>crmgr</b> is a utility for debugging Curia and its applications. It features editing and checking of a database. It can be used for the database applications with shell scripts. This command is used in the above format. <i>name</i> specifies a database name. <i>key</i> specifies the key of a record. <i>val</i> specifies the value of a record.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#curiacli.</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>make the file sparse.</dd> 
<dt><b>-bnum </b><i>num</i></dt> 
<dd>specify the number of the elements of the bucket array.</dd> 
<dt><b>-dnum </b><i>num</i></dt> 
<dd>specify the number of division of the database.</dd> 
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
<dd>specify the storing mode for `CR_DKEEP'.</dd> 
<dt><b>-cat</b></dt> 
<dd>specify the storing mode for `CR_DCAT'.</dd> 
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
<dt><b>-lob</b></dt> 
<dd>handle large objects.</dd> 
<dt><b>-n</b></dt> 
<dd>do not output the tailing newline.</dd> 
<dt><b>-k</b></dt> 
<dd>output keys only.</dd> 
<dt><b>-v</b></dt> 
<dd>output values only.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b><a href="/docs/linux/man/1-crtsv/">crtsv</a></b>(1), <b>curia</b>(3), <b>cropen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
