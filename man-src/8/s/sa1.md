---
title: "sa1(8)"
name: "sa1"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sa1/"
description: "sa1 – Collect and store binary data in the system activity daily data file."
---

<p>sa1 – Collect and store binary data in the system activity daily data file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/usr/libexec/sysstat/sa1 [ --boot | --rotate [ iso ] | --sleep
    | interval count ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sa1</b> command is a shell procedure variant of the <b>sadc</b> command and handles all of the flags and parameters of that command. The <b>sa1</b> command collects and stores binary data in the current standard system activity daily data file.</p>
<p>The standard system activity daily data file is named <i>saDD </i>unless <b>sadc</b>'s option <b>-D </b>is used, in which case its name is <i>saYYYYMMDD</i>, where <i>YYYY </i>stands for the current year, <i>MM </i>for the current month and <i>DD</i> for the current day. By default it is located in the <i>/var/log/sysstat</i> directory.</p>
<p>The <i>interval </i>and <i>count</i> parameters specify that the record should be written <i>count </i>times at <i>interval</i> seconds. If no arguments are given to <b>sa1</b> then a single record is written.</p>
<p>The <b>sa1</b> command is designed to be started automatically by the <b>cron </b>command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--boot</b></dt> 
<dd>This option tells <b>sa1 </b>that the <b>sadc</b> command should be called without specifying the <i>interval </i>and <i>count</i> parameters in order to insert a dummy record, marking the time when the counters restart from 0.</dd> 
<dt><b>--rotate [ iso ]</b></dt> 
<dd>Use this option to tell <b>sa1 </b>to insert a record of statistics to the standard <i>saDD</i> system activity daily data file of the previous day. This should be done shortly after midnight (on day DD+1) in order to make sure that the data file covers the whole day, including the last interval of time just before midnight. Adding the <b>iso</b> keyword tells <b>sa1</b> to use <i>saYYYYMMDD</i> instead of <i>saDD</i> as the standard system activity daily data file name.</dd> 
<dt><b>--sleep</b></dt> 
<dd>This option tells <b>sa1 </b>that the <b>sadc</b> command should insert a comment indicating that the system is entering or leaving sleep mode (i.e. system suspend or hibernation).  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To collect data (including those from disks) every 10 minutes, place the following entry in your root crontab file:</p>
<p><b>0,10,20,30,40,50 * * * * /usr/libexec/sysstat/sa1 1 1 -S DISK</b></p>
<p>To rotate current system activity daily data file, ensuring it is complete, place the following entry in your root crontab file:</p>
<p><b>0 0 * * * /usr/libexec/sysstat/sa1 --rotate</b></p>
 <h3>Debian note</h3>
<p>The Debian sysstat package has already placed such an entry in your system crontab. Please refer to the <i>/usr/share/doc/sysstat/README.Debian</i> file for details.</p>
 <h2>FILES</h2>
<p><i>/var/log/sysstat/saDD</i> <br/> <i>/var/log/sysstat/saYYYYMMDD</i></p>
<p>The standard system activity daily data files and their default location. <i>YYYY </i>stands for the current year, <i>MM </i>for the current month and <i>DD</i> for the current day.</p> <h2>AUTHOR</h2>
<p>Sebastien Godard (sysstat &lt;at&gt; orange.fr)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/8-sadc/">sadc</a></b>(8), <b><a href="/docs/linux/man/8-sa2/">sa2</a></b>(8), <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1), <b><a href="/docs/linux/man/5-sysstat/">sysstat</a></b>(5)</p>
<p><i>https://github.com/sysstat/sysstat</i> <br/> <i>https://sysstat.github.io/</i></p>
