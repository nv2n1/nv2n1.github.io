---
title: "uptimed(8)"
name: "uptimed"
section: "8"
letter: "u"
url: "/docs/linux/man/8-uptimed/"
description: "uptimed – daemon to record uptime records"
---

<p>uptimed – daemon to record uptime records</p>
 <h2>SYNOPSIS</h2>
<pre><code>uptimed [ -?bv ] [ -e &lt;email&gt; ] [ -i &lt;interval&gt; ] [ -m &lt;count&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>uptimed</b> program.</p>
<p><b>uptimed</b> is a daemon that records statistics about a machine's uptime. Use the <b>uprecords(1)</b> program to get uptime record statistics.</p>
 <h2>OPTIONS</h2>
<p>These command-line options override settings in the configuration file <b>/etc/uptimed.conf</b></p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show usage</dd> 
<dt><b>-b</b></dt> 
<dd>Create bootid and exit. This option is ignored on BSD systems, because the BSD kernel keeps a static boot time variable in memory so Uptimed does not need to cache this value.</dd> 
<dt><b>-p</b> &lt;file&gt;</dt> 
<dd>Write PID to pidfile &lt;file&gt;</dd> 
<dt><b>-e</b> &lt;email&gt;</dt> 
<dd>Send mail to &lt;email&gt; at milestones/records</dd> 
<dt><b>-i</b> &lt;interval&gt;</dt> 
<dd>Use &lt;interval&gt; seconds for loop</dd> 
<dt><b>-m</b> &lt;count&gt;</dt> 
<dd>Log a maximum of &lt;count&gt; entries</dd> 
<dt><b>-t</b> &lt;timespec&gt;</dt> 
<dd>Set the minimum uptime to be considered a record</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uprecords</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Rob Kaper &lt;cap@capsi.com&gt;.</p>
<p>This manual page was written by Alan Ford &lt;alan@whirlnet.co.uk&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>uptimed</b> version 0.3.7.</p>
