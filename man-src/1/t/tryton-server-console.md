---
title: "tryton-server-console(1)"
name: "tryton-server-console"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tryton-server-console/"
description: "trytond-console – Tryton Application Platform (Worker)"
---

<p>trytond-console – Tryton Application Platform (Worker)</p> <h2>SYNOPSIS</h2>
<pre><code>trytond-console [-h] [--version] [-c FILE [FILE ...]] -d DATABASE</code></pre><h2>DESCRIPTION</h2>
<p>Tryton is a high-level general purpose application platform written in Python and using PostgreSQL as database engine. It is the core base of an ERP.</p>
<p>This script runs a console providing access to a live instance.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c FILE [FILE ...], --config FILE [FILE ...]</b></dt> 
<dd>specify configuration files</dd> 
<dt><b>--dev</b></dt> 
<dd>enable development mode (caching disabled)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>enable verbose mode</dd> 
<dt><b>-d DATABASE [DATABASE ...], --database DATABASE [DATABASE ...]</b></dt> 
<dd>specify the database name</dd> 
<dt><b>--histsize HISTSIZE</b></dt> 
<dd>the number of commands to remember in the command history</dd> 
<dt><b>--readonly</b></dt> 
<dd>start a readonly transaction  </dd>
</dl> <h2>FILES</h2>
<p><b>/etc/tryton/trytond.conf</b>, <b>/etc/tryton/trytond_log.conf</b></p>
 <h2>SEE ALSO</h2>
<p><i>trytond</i>(1), <i>trytond-admin</i>(1), <i>trytond-cron</i>(1), <i>trytond-stat</i>(1), <i>trytond-worker</i>(1), <i>tryton</i>(1)</p>
 <h2>HOMEPAGE</h2>
<p>More information the Tryton project can be found at &lt;<i>http://www.tryton.org/</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>Tryton server was written by the Tryton project &lt;<i>http://www.tryton.org/</i>&gt;.</p>
<p>This manual page was written by Mathias Behrle &lt;<i>mbehrle@debian.org</i>&gt;.</p>
