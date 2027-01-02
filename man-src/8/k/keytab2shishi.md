---
title: "keytab2shishi(8)"
name: "keytab2shishi"
section: "8"
letter: "k"
url: "/docs/linux/man/8-keytab2shishi/"
description: "keytab2shishi – Shishi host key conversion tool"
---

<p>keytab2shishi – Shishi host key conversion tool</p> <h2>SYNOPSIS</h2>
<pre><code>keytab2shishi [OPTION]... [INFILE [OUTFILE]]...</code></pre><h2>DESCRIPTION</h2>
<p>Read keytab data from INFILE (usually <i>/etc/krb5.keytab</i>) and write Shishi hostkeys to OUTFILE. If INFILE and OUTFILE are not specified, use the defaults.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-R</b>, <b>--reverse</b></dt> 
<dd>Reverse action, read Shishi hostkeys from INFILE and write</dd> 
<dt>keytab data to OUTFILE.</dt> 
<dd>(default=off)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce verbose output.</dd>
<dd>Use multiple times to increase amount of information.</dd></dl>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't produce any diagnostic output. (default=off)</dd>
</dl>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>keytab2shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>keytab2shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info keytab2shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
