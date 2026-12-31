---

title: "dptsv(1)"
name: "dptsv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dptsv/"
description: "dptsv – mutual converter between TSV and QDBM Depot database"
---

<p>dptsv – mutual converter between TSV and QDBM Depot database</p> <h2>SYNOPSIS</h2>
<pre><code>dptsv import [-bnum num] [-bin] name
dptsv export [-bin] name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dptsv</b> commands.</p>
<p>The command <i>dptsv</i> features mutual conversion between a database of Depot and a TSV text. This command is useful when data exchange with another version of QDBM or another DBM, or when data exchange between systems which have different byte orders. This command is used in the above format. <i>name</i> specifies a database name.</p>
<p>The subcommand <b>export</b> reads TSV data from the standard input. If a key overlaps, the latter is adopted. <b>-bnum</b> specifies the number of the elements of the bucket array. The subcommand <b>import</b> writes TSV data to the standard output.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the file:///usr/share/doc/qdbm-doc/spex.html#depotcli.</p>
<dl> 
<dt><b>-bnum </b><i>num</i></dt> 
<dd>specify the number of the elements of the bucket array.</dd> 
<dt><b>-bin</b></dt> 
<dd>treat records as Base64 format.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For example, to make a database to search `/etc/password' by a user name, perform the following command. <br/> <b> cat /etc/passwd | tr ':' '' | dptsv import casket</b> <br/>
</p>
<p>Thus, to retrieve the information of a user `mikio', perform the following command. <br/> <b> dpmgr get casket mikio</b> <br/>
</p> <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b><a href="/docs/linux/man/1-dpmgr/">dpmgr</a></b>(1), <b>dpopen</b>(3).</p> <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian project (but may be used by others).</p>
