---

title: "pmdate(1)"
name: "pmdate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdate/"
description: "pmdate – display an offset date"
---

<p><b>pmdate</b> - display an offset date</p> <h2>SYNOPSIS</h2>
<pre><code>pmdate [offset ...] format</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdate</b> displays the current date and/or time, with an optional offset.</p>
<p>An <i>offset</i> is specified with a leading sign (``+'' or ``-''), followed by an integer value, followed by one of the following ``scale'' specifiers;</p>
<dl> 
<dt>S</dt> 
<dd>seconds</dd> 
<dt>M</dt> 
<dd>minutes</dd> 
<dt>H</dt> 
<dd>hours</dd> 
<dt>d</dt> 
<dd>days</dd> 
<dt>m</dt> 
<dd>months</dd> 
<dt>y</dt> 
<dd>years</dd>
</dl>
<p>The output <i>format</i> follows the same rules as for <b><a href="/docs/linux/man/1-date/">date</a></b>(1) and <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3).</p>
<p>For example, the following will display the date a week ago as DDMMYYYY; <br/> pmdate -7d %d%m%Y <br/>
</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
