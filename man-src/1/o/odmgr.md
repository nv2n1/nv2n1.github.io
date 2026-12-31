---

title: "odmgr(1)"
name: "odmgr"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odmgr/"
description: "odmgr – administration utility for QDBM Odeum"
---

<p>odmgr – administration utility for QDBM Odeum</p> <h2>SYNOPSIS</h2>
<pre><code>odmgr create name
odmgr put [-uri str] [-title str] [-author str] [-date str] [-wmax num] [-keep] name [file]
odmgr out [-id] name expr
odmgr get [-id] [-t|-h] name expr
odmgr search [-max num] [-or] [-idf] [-t|-h|-n] name words...
odmgr list [-t|-h] name
odmgr optimize name
odmgr inform name
odmgr merge name elems...
odmgr remove name
odmgr break [-h|-k|-s] [file]
odmgr version</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>odmgr</b> commands.</p>
<p><b>odmgr</b> is a utility for debugging Odeum and its applications. It features editing and checking of a database. It can be used for full-text search systems with shell scripts. This command is used in the above format. <i>name</i> specifies a database name. <i>file</i> specifies a file name, <i>expr</i> specifies the URI or the ID number of a document, <i>words</i> specifies searching words. <i>elems</i> specifies element databases.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#odeumcli .</p>
<dl> 
<dt><b>-uri </b></dt> 
<dd>specify the URI of the document explicitly.</dd> 
<dt><b>-title </b><i>str</i></dt> 
<dd>specify the title of the document.</dd> 
<dt><b>-author </b><i>str</i></dt> 
<dd>specify the author of the document.</dd> 
<dt><b>-date </b><i>str</i></dt> 
<dd>specify the modified date of the document.</dd> 
<dt><b>-wmax </b><i>num</i></dt> 
<dd>specify the max number of words to be stored.</dd> 
<dt><b>-keep</b></dt> 
<dd>the storing mode is not to be overwrite.</dd> 
<dt><b>-id</b></dt> 
<dd>specify a document not by a URI but by an ID number.</dd> 
<dt><b>-t</b></dt> 
<dd>output the details of a document in tab separated format.</dd> 
<dt><b>-h</b></dt> 
<dd>output the details of a document in human-readable format.</dd> 
<dt><b>-k</b></dt> 
<dd>output keywords of a document.</dd> 
<dt><b>-s</b></dt> 
<dd>output summary of a document.</dd> 
<dt><b>-max </b><i>num</i></dt> 
<dd>specify the max number of documents of the output.</dd> 
<dt><b>-or</b></dt> 
<dd>perform OR search, nut AND search.</dd> 
<dt><b>-idf</b></dt> 
<dd>tune scores with IDF.</dd> 
<dt><b>-n</b></dt> 
<dd>show ID numbers and scores only.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b><a href="/docs/linux/man/1-odidx/">odidx</a></b>(1), <b>odeum</b>(3). <b>odopen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
