---
title: "sa2(8)"
name: "sa2"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sa2/"
description: "sa2 – Create a report from the current standard system activity daily data file."
---

<p>sa2 – Create a report from the current standard system activity daily data file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/usr/libexec/sysstat/sa2</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sa2 </b>command is a shell procedure variant of the <b>sar</b> command which writes a daily report in the <i>sarDD </i>or the <i>sarYYYYMMDD </i>file, where <i>YYYY </i>stands for the current year, <i>MM </i>for the current month and <i>DD</i> for the current day. By default the report is saved in the <i>/var/log/sysstat</i> directory. The <b>sa2</b> command will also remove reports more than one week old by default. You can however keep reports for a longer (or a shorter) period by setting the <b>HISTORY</b> environment variable. Read the <b><a href="/docs/linux/man/5-sysstat/">sysstat</a></b>(5) manual page for details.</p>
<p>The <b>sa2 </b>command accepts most of the flags and parameters of the <b>sar </b>command.</p>
<p>The <b>sa2 </b>command is designed to be started automatically by the <b>cron </b>command.</p>
 <h2>EXAMPLES</h2>
<p>To run the <b>sa2</b> command daily, place the following entry in your root crontab file:</p>
<p><b>5 19 * * 1-5 /usr/libexec/sysstat/sa2 -A</b></p>
<p>This will generate by default a daily report called <i>sarDD </i>in the <i>/var/log/sysstat</i> directory, where the <i>DD </i>parameter is a number representing the day of the month.</p> <h3>Debian note</h3>
<p>The Debian sysstat package has already placed such an entry in your system crontab. Please refer to the <i>/usr/share/doc/sysstat/README.Debian</i> file for details.</p> <h2>FILES</h2>
<p><i>/var/log/sysstat/sarDD</i> <br/> <i>/var/log/sysstat/sarYYYYMMDD</i></p>
<p>The standard system activity daily report files and their default location. <i>YYYY </i>stands for the current year, <i>MM </i>for the current month and <i>DD </i>for the current day.</p> <h2>AUTHOR</h2>
<p>Sebastien Godard (sysstat &lt;at&gt; orange.fr)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/8-sadc/">sadc</a></b>(8), <b><a href="/docs/linux/man/8-sa1/">sa1</a></b>(8), <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1), <b><a href="/docs/linux/man/5-sysstat/">sysstat</a></b>(5)</p>
<p><i>https://github.com/sysstat/sysstat</i> <br/> <i>https://sysstat.github.io/</i></p>
