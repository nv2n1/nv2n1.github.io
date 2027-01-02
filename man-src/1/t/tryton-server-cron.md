---
title: "tryton-server-cron(1)"
name: "tryton-server-cron"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tryton-server-cron/"
description: "trytond-cron – Tryton Application Platform (Cron)"
---

<p>trytond-cron – Tryton Application Platform (Cron)</p> <h2>SYNOPSIS</h2>
<pre><code>trytond-cron [-h] [--version] [-c FILE [FILE ...]] [-v] [--dev] [-d DATABASE [DATABASE ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Tryton is a high-level general purpose application platform written in Python and using PostgreSQL as database engine. It is the core base of an ERP.</p>
<p>This script runs the dedicated cron part of the server.</p> <h2>OPTIONS</h2>
<p>Usage: trytond-cron [options]</p>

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
<dt><b>--pidfile FILE</b></dt> 
<dd>file where the server pid will be stored</dd> 
<dt><b>--logconf FILE</b></dt> 
<dd>logging configuration file (ConfigParser format)</dd> 
<dt><b>--coroutine</b></dt> 
<dd>use coroutine for concurrency</dd> 
<dt><b>-1, --once</b></dt> 
<dd>only run the pending tasks and halt  </dd>
</dl> <h2>FILES</h2>
<p><b>/etc/tryton/trytond.conf</b>, <b>/etc/tryton/trytond_log.conf</b></p>
 <h2>SEE ALSO</h2>
<p><i>trytond</i>(1), <i>trytond-admin</i>(1), <i>trytond-console</i>(1), <i>trytond-stat</i>(1), <i>trytond-worker</i>(1), <i>tryton</i>(1)</p>

 <h2>HOMEPAGE</h2>
<p>More information the Tryton project can be found at &lt;<i>http://www.tryton.org/</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>Tryton server was written by the Tryton project &lt;<i>http://www.tryton.org/</i>&gt;.</p>
<p>This manual page was written by Daniel Baumann &lt;<i>daniel@debian.org</i>&gt; and Mathias Behrle &lt;<i>mbehrle@debian.org</i>&gt;.</p>
