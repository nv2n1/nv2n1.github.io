---
title: "ccache2shishi(1)"
name: "ccache2shishi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccache2shishi/"
description: "ccache2shishi – Shishi user ticket conversion tool"
---

<p>ccache2shishi – Shishi user ticket conversion tool</p> <h2>SYNOPSIS</h2>
<pre><code>ccache2shishi [OPTION]... [INFILE [OUTFILE]]...</code></pre><h2>DESCRIPTION</h2>
<p>Read ccache data from INFILE (usually <i>/tmp/krb5cc_UID</i>) and write Shishi tickets to OUTFILE. If INFILE and OUTFILE are not specified, use the defaults.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce verbose output.</dd>
<dd>Use multiple times to increase amount of information.</dd></dl>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't produce any diagnostic output. (default=off)</dd>
</dl>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ccache2shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ccache2shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ccache2shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
