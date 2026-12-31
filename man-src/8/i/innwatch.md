---
title: "innwatch(8)"
name: "innwatch"
section: "8"
letter: "i"
url: "/docs/linux/man/8-innwatch/"
description: "innwatch – Monitor the state of INN and the system"
---

<p>innwatch – Monitor the state of INN and the system</p> <h2>SYNOPSIS</h2>
<pre><code>innwatch [-f ctlfile] [-i seconds] [-l logfile] [-t seconds]</code></pre><h2>DESCRIPTION</h2>
<p><b>innwatch</b> is normally started and stopped by <b>rc.news</b> when <i>doinnwatch</i> is set to true in <i>inn.conf</i>. Every <i>innwatchsleeptime</i> seconds, as set in <i>inn.conf</i> as well as other parameters tuning its behaviour, <b>innwatch</b> examines the load average, and the number of free blocks and inodes on the spool partition, as described by its control file, <i>innwatch.ctl</i> in <i>pathetc</i>.</p>
<p>If the load gets too high, or the disk gets too full, it throttles the server. When the condition restores, it unblocks the server. In addition, on each pass through the loop, it will check the logfile <i>pathlog</i>/news.crit to see if it has been modified, and send mail to the news administrator if so.</p>
<p>Upon receipt of an interrupt signal (SIGINT), <b>innwatch</b> will report its status in the file <i>innwatch.status</i> in <i>pathrun</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Specify the control file to use, other than the default of <i>innwatch.ctl</i> in <i>pathetc</i>.</dd> 
<dt><b>-i</b> <i>seconds</i></dt> 
<dd>With this option, <b>innwatch</b> has an initial sleep of <i>seconds</i> seconds at startup. This is useful when <b>innwatch</b> is started at the same time as INN, so that it can wait a little before beginning performing its checks.</dd> 
<dt><b>-l</b> <i>logfile</i></dt> 
<dd>Specify a log file to watch, other than the default of <i>news.crit</i>.</dd> 
<dt><b>-t</b> <i>seconds</i></dt> 
<dd>Specify the period in seconds between checks, to override the value set in <i>inn.conf</i>.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Mike Cooper &lt;mcooper@usc.edu&gt;, with modifications by &lt;kre@munnari.oz.au&gt;, Steve Groom &lt;stevo@elroy.jpl.nasa.gov&gt; and Christophe Wolfhugel &lt;wolf@pasteur.fr&gt;. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/5-innwatch-ctl/">innwatch.ctl</a>(5), <a href="/docs/linux/man/5-newslog/">newslog</a>(5), <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8).</p>
