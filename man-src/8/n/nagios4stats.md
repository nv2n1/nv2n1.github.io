---
title: "nagios4stats(8)"
name: "nagios4stats"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nagios4stats/"
description: "nagios4stats – report statistics information from the nagios system"
---

<p>nagios4stats – report statistics information from the nagios system</p>
 <h2>SYNOPSIS</h2>
<pre><code>nagios4stats [-hVL] [-c config] [-m] [-d]</code></pre><h2>DESCRIPTION</h2>
<p><b>nagios4stats</b> Is a program designed to provide information on the running nagios system. It can provide a brief summary of information, or it can be used to export specific information about the nagios system into an MRTG-compatible format. For more information please consult the nagios online documentation available at http://www.nagios.org or the documentation available with your nagios server's web page.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>|--config=FILE</dt> 
<dd>The main configuration file. On debian systems this defaults to /etc/nagios4/nagios.cfg</dd> 
<dt><b>-m</b>|--mrtg</dt> 
<dd>Print output in MRTG-compatible format. For more details run nagios4stats with --help</dd> 
<dt><b>-d</b>|--data=VARS</dt> 
<dd>Comma-seperated list of variables to output in MRTG format. For more details run nagios4stats with --help.</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>A helpful usage message</dd> 
<dt><b>-V</b>|--version</dt> 
<dd>Print version information</dd> 
<dt><b>-L</b>|--license</dt> 
<dd>Print license details  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/nagios4</dt> 
<dd>Default configuration directory for nagios4  </dd>
</dl> <h2>AUTHOR</h2>
<p>nagios4 is written and maintained by Ethan Galstad &lt;nagios@nagios.org&gt;. This manual page was written by sean finney &lt;seanius@debian.org&gt; for the Debian GNU/Linux operating system (but it may be freely used, modified, and redistributed by others).</p>
