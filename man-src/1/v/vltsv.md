---

title: "vltsv(1)"
name: "vltsv"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vltsv/"
description: "vltsv – mutual converter between TSV and Villa database"
---

<p>vltsv – mutual converter between TSV and Villa database</p> <h2>SYNOPSIS</h2>
<pre><code>vltsv import [-bin] name
vltsv export [-bin] name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vltsv</b> commands.</p>
<p>The command <b>vltsv</b> features mutual conversion between a database of Villa and a TSV text. This command is useful when data exchange with another version of QDBM or another DBM, or when data exchange between systems which have different byte orders. This command is used in the above format. <i>name</i> specifies a database name.</p>
<p>The subcommand <b>export</b> reads TSV data from the standard input. The subcommand <b>import</b> writes TSV data to the standard output.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#villacli.</p>
<dl> 
<dt><b>-bin</b></dt> 
<dd>treat records as Base64 format.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For example, to make a database to search `/etc/password' by a user name, perform the following command. <br/> <b> cat /etc/passwd | tr ':' '' | vltsv import casket</b> <br/>
</p>
<p>Thus, to retrieve the information of a user `mikio', perform the following command. <br/> <b> vlmgr get casket mikio</b> <br/>
</p> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b><a href="/docs/linux/man/1-vlmgr/">vlmgr</a></b>(1), <b>villa</b>(3), <b>vlopen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
