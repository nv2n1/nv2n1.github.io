---

title: "pmiestatus(1)"
name: "pmiestatus"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmiestatus/"
description: "pmiestatus – display information from pmie stats file"
---

<p><b>pmiestatus</b> - display information from pmie stats file</p> <h2>SYNOPSIS</h2>
<pre><code>pmiestatus statsfile [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmiestatus</b> displays information used to identify a running <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) process. It is mostly used by <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1) and <b>pmie_daily</b>(1) when they hunt for instances of <b>pmie</b> to check against the control file.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_TMP_DIR/pmie/*</i></dt> 
<dd>pmie stats files</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1), <b>pmie_daily</b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
