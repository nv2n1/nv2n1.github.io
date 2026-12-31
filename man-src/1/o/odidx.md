---

title: "odidx(1)"
name: "odidx"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odidx/"
description: "odidx – indexer of document files"
---

<p>odidx – indexer of document files</p> <h2>SYNOPSIS</h2>
<pre><code>odidx register [-l file] [-wmax num] [-tsuf sufs] [-hsuf sufs] name[dir]
odidx relate name
odidx purge name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>odidx</b> commands.</p>
<p>The command <b>odidx</b> is a utility for indexing files on the local file system. This command is useful for a full-text search system of a Web site. Supported file format are plain text and HTML. Supported character encoding are US-ASCII and ISO-8859-1. The URI of each document is specified with the path of its file. Attributes named as <i>title</i> and <i>date</i> are given to each documents. When a document is already existing in the database, it is registered if its last modification time is newer, or it is ignored. Modification times are stored in the sub database `_mtime' in the main database directory. Score information are stored in the sub database `_score' in the main database directory. This command is used in the above format. <i>name</i> specifies a database name. <i>dir</i> specifies a directory name.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#odeumcli.</p>
<dl> 
<dt><b>-l </b><i>file</i></dt> 
<dd>read a file and get list of paths of files to register. If `-' is specified, the standard input is read.</dd> 
<dt><b>-wmax </b><i>num</i></dt> 
<dd>specify the max number of words to be stored in the document database.</dd> 
<dt><b>-tsuf </b><i>sufs</i></dt> 
<dd>specify suffixes of plain text files in comma separated format. The default is `-tsuf .txt,.text'.</dd> 
<dt><b>-hsuf </b><i>sufs</i></dt> 
<dd>specify suffixes of HTML files in comma separated format. The default is `-hsuf .html,.htm'.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For example, to register files which are under `/home/mikio' and whose suffix are `.txt', `.c', or `.h', perform the following command. <br/> <b> odidx register -tsuf &quot;.txt,.c,.h&quot; -hsuf &quot;&quot; casket /home/mikio</b> <br/>
</p>
<p>Thus, to retrieve documents which include `unix' and `posix' and show the top 8 terms, perform the following command. <br/> <b> odmgr search -max 8 -h casket &quot;unix posix&quot;</b> <br/>
</p> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b><a href="/docs/linux/man/1-odmgr/">odmgr</a></b>(1), <b>odeum</b>(3), <b>odopen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
