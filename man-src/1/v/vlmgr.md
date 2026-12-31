---

title: "vlmgr(1)"
name: "vlmgr"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlmgr/"
description: "vlmgr – administration utility for QDBM Villa"
---

<p>vlmgr – administration utility for QDBM Villa</p> <h2>SYNOPSIS</h2>
<pre><code>vlmgr create [-cz|-cy|-cx] name
vlmgr put [-kx|-ki] [-vx|-vi|-vf] [-keep|-cat|-dup] name key val
vlmgr out [-l] [-kx|-ki] name key
vlmgr get [-nl] [-l] [-kx|-ki] [-ox] [-n] name key
vlmgr list [-nl] [-k|-v] [-kx|-ki] [-ox] [-top key] [-bot key] [-gt] [-lt] [-max num] [-desc] name
vlmgr optimize name
vlmgr inform [-nl] name
vlmgr remove name
vlmgr repair [-ki] name
vlmgr exportdb [-ki] name file
vlmgr importdb [-ki] name file
vlmgr version</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vlmgr</b> commands.</p>
<p><b>vlmgr</b> is a utility for debugging Villa and its applications. It features editing and checking of a database. It can be used for database applications with shell scripts. This command is used in the above format. <i>name</i> specifies a database name. <i>key</i> specifies the key of a record. <i>val</i> specifies the value of a record.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#villacli.</p>
<dl> 
<dt><b>-cz</b></dt> 
<dd>compress leaves in the database with ZLIB.</dd> 
<dt><b>-cy</b></dt> 
<dd>compress leaves in the database with LZO.</dd> 
<dt><b>-cx</b></dt> 
<dd>compress leaves in the database with BZIP2.</dd> 
<dt><b>-l</b></dt> 
<dd>all records corresponding the key are dealt.</dd> 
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
<dd>specify the storing mode for `VL_DKEEP'.</dd> 
<dt><b>-cat</b></dt> 
<dd>specify the storing mode for `VL_DCAT'.</dd> 
<dt><b>-dup</b></dt> 
<dd>specify the storing mode for `VL_DDUP'.</dd> 
<dt><b>-nl</b></dt> 
<dd>open the database without file locking.</dd> 
<dt><b>-top </b><i>key</i></dt> 
<dd>specify the top key of listing.</dd> 
<dt><b>-bot </b><i>key</i></dt> 
<dd>specify the bottom key of listing.</dd> 
<dt><b>-gt</b></dt> 
<dd>do not include the top key of listing.</dd> 
<dt><b>-lt</b></dt> 
<dd>do not include the bottom key of listing.</dd> 
<dt><b>-max </b><i>num</i></dt> 
<dd>specify the max number of listing.</dd> 
<dt><b>-desc</b></dt> 
<dd>list in descending order.</dd> 
<dt><b>-ox</b></dt> 
<dd>treat the output as a binary expression of hexadecimal notation.</dd> 
<dt><b>-n</b></dt> 
<dd>do not output the tailing newline.</dd> 
<dt><b>-k</b></dt> 
<dd>output keys only.</dd> 
<dt><b>-v</b></dt> 
<dd>output values only.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3) <b><a href="/docs/linux/man/1-vltsv/">vltsv</a></b>(1), <b>villa</b>(3), <b>vlopen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
