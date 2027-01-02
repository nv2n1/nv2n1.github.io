---
title: "sarg-reports(1)"
name: "sarg-reports"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sarg-reports/"
description: "sarg-reports – Daily/Weekly/Monthly squid usage reports creation tool"
---

<p>sarg-reports – Daily/Weekly/Monthly squid usage reports creation tool</p> <h2>SYNOPSIS</h2>
<pre><code>sarg-reports [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sarg-reports</b> command.</p>
<p><b>sarg-reports</b> is a script written to automate the SARG (a powerful squid log analyzer) reports and log management. Sarg itself, provide to end user a generic interface to create reports based on squid access log (begin of log to current date). sarg-reports is useful because it allow you to easly create and manage Daily, Weekly and Monthly reports.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>manual</b></dt> 
<dd>Create Manual report</dd> 
<dt><b>today</b></dt> 
<dd>Create Today report</dd> 
<dt><b>daily</b></dt> 
<dd>Create Daily report</dd> 
<dt><b>weekly</b></dt> 
<dd>Create Weely report</dd> 
<dt><b>monthly</b></dt> 
<dd>Create Monthly report</dd>
</dl> <h2>CRONTAB</h2>
<p>If you want the reports can be generated automatically insert the following lines (the today report creation time depend mostly of your sarg server load average, tune it):</p>
<p>PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin <br/> 00 08-18/1 * * * sarg-reports today <br/> 00 00 * * * sarg-reports daily <br/> 00 01 * * 1 sarg-reports weekly <br/> 30 02 1 * * sarg-reports monthly <br/>
</p>
<p>REMEMBER: if you use logrotate, configure it to retain enough logs to ensure availability of data for the longest period for which you need a report. Log rotation frequency is unimportant. See https://sourceforge.net/p/sarg/wiki/Keeping%20enough%20log%20to%20process/ This version of sarg-reports will use the log file defined in sarg.conf and also prior log files which have been rotated out of that location.</p> <h2>VARIABLES</h2>
<p>Check before using the sarg-reports that the following variables are set to file /etc/sarg/sarg-reports.conf</p>
<dl> 
<dt><b>SARG</b></dt> 
<dd>The sarg executable location</dd> 
<dt><b>CONFIG</b></dt> 
<dd>The sarg main configuration file location</dd> 
<dt><b>HTMLOUT</b></dt> 
<dd>Location where will be saved the reports</dd> 
<dt><b>LASTLOGDAILY</b></dt> 
<dd>Set the number of previous daily/today/manual reports to keep</dd> 
<dt><b>LASTLOGWEEKLY</b></dt> 
<dd>Set the number of previous weekly reports to keep</dd> 
<dt><b>LASTLOGMONTHLY</b></dt> 
<dd>Set the number of previous monthly reports to keep</dd> 
<dt><b>PAGETITLE</b></dt> 
<dd>The title of main index page</dd> 
<dt><b>LOGOIMG</b></dt> 
<dd>Image logo to view in main index page</dd> 
<dt><b>LOGOLINK</b></dt> 
<dd>HTTP web page link of logo</dd> 
<dt><b>DAILY</b></dt> 
<dd>Word 'daily' translation, translate it to your language</dd> 
<dt><b>WEEKLY</b></dt> 
<dd>Word 'weekly' translation, translate it to your language</dd> 
<dt><b>MONTHLY</b></dt> 
<dd>Word 'monthly' translation, translate it to your language</dd> 
<dt><b>EXCLUDELOG1</b></dt> 
<dd>Exclude text from cron emails (normally, sarg, during cron activity, if it don't find any valid records,</dd> 
<dt><b>EXCLUDELOG2</b></dt> 
<dd>It will output an error message (usually on 'today' reports). I don't want to be warned by email about this, so, i wrote the 'text' that will be never logged. This is useful to receive email of real problems only.</dd> 
<dt><b>EXCLUDELOG3</b></dt> 
<dd>This is debian-specific and used to filter the covered period message</dd>
</dl> <h2>AUTHOR</h2>
<p>sarg-reports was written by Ugo Viti &lt;ugo.viti@initzero.it&gt;</p>
<p>This manual page was written by Juan Angulo Moreno &lt;juan@apuntale.com&gt;, for the Debian project (but may be used by others).</p>
