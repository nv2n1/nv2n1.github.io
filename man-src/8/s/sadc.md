---
title: "sadc(8)"
name: "sadc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sadc/"
description: "sadc – System activity data collector."
---

<p>sadc – System activity data collector.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/usr/libexec/sysstat/sadc [ -C comment ] [ -D ] [
    -F ] [ -f ] [ -L ] [ -V ] [ -S { keyword[,...] | ALL | XALL }
    ] [ interval [ count ] ] [ outfile
    ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sadc</b> command samples system data a specified number of times (<i>count</i>) at a specified interval measured in seconds (<i>interval</i>). It writes in binary format to the specified <i>outfile </i>or to standard output. If <i>outfile</i> is set to <b>-</b>, then <b>sadc</b> uses the standard system activity daily data file (see below). In this case, if the file already exists, <b>sadc</b> will overwrite it if it is from a previous month. By default <b>sadc</b> collects most of the data available from the kernel. But there are also optional metrics, for which the relevant options must be explicitly passed to <b>sadc </b>to be collected (see option <b>-S </b>below).</p>
<p>The standard system activity daily data file is named <i>saDD </i>unless option <b>-D</b> is used, in which case its name is <i>saYYYYMMDD</i>, where <i>YYYY </i>stands for the current year, <i>MM </i>for the current month and <i>DD</i> for the current day. By default it is located in the <i>/var/log/sysstat</i> directory. Yet it is possible to specify an alternate location for it: If <i>outfile</i> is a directory (instead of a plain file) then it will be considered as the directory where the standard system activity daily data file will be saved.</p>
<p>When the <i>count</i> parameter is not specified, <b>sadc</b> writes its data endlessly. When both <i>interval </i>and <i>count</i> are not specified, and option <b>-C</b> is not used, a dummy record, which is used at system startup to mark the time when the counter restarts from 0, will be written. For example, one of the system startup script may write the restart mark to the daily data file by the command entry:</p>
<p><b>/usr/libexec/sysstat/sadc -</b></p>
<p>The <b>sadc </b>command is intended to be used as a backend to the <b>sar </b>command.</p>
<p>Note: The <b>sadc</b> command only reports on local activities.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C </b><i>comment</i></dt> 
<dd>When neither the <i>interval </i>nor the <i>count</i> parameters are specified, this option tells <b>sadc</b> to write a dummy record containing the specified <i>comment</i> string. This comment can then be displayed with option <b>-C </b>of <b>sar</b>.</dd> 
<dt><b>-D</b></dt> 
<dd>Use <i>saYYYYMMDD </i>instead of <i>saDD</i> as the standard system activity daily data file name.</dd> 
<dt><b>-F</b></dt> 
<dd>The creation of <i>outfile</i> will be forced. If the file already exists and has a format unknown to <b>sadc</b> then it will be truncated. This may be useful for daily data files created by an older version of <b>sadc</b> and whose format is no longer compatible with current one.</dd> 
<dt><b>-f</b></dt> 
<dd>fdatasync() will be used to ensure data is written to disk. This differs from the normal operation in that a sudden system reset is less likely to result in the <i>saDD</i> datafiles being corrupted. However, this is at the expense of performance within the <b>sadc</b> process as forward progress will be blocked while data is written to underlying disk instead of just to cache.</dd> 
<dt><b>-L</b></dt> 
<dd><b>sadc</b> will try to get an exclusive lock on the <i>outfile</i> before writing to it or truncating it. Failure to get the lock is fatal, except in the case of trying to write a normal (i.e. not a dummy and not a header) record to an existing file, in which case <b>sadc</b> will try again at the next interval. Usually, the only reason a lock would fail would be if another <b>sadc </b>process were also writing to the file. This can happen when <b>cron</b> is used to launch <b>sadc</b>. If the system is under heavy load, an old <b>sadc</b> might still be running when <b>cron</b> starts a new one. Without locking, this situation can result in a corrupted system activity file.</dd> 
<dt><b>-S { </b><i>keyword</i><b>[,...] | ALL | XALL }</b></dt> 
<dd>Possible keywords are <b>DISK</b>, <b>INT</b>, <b>IPV6</b>, <b>POWER</b>, <b>SNMP</b>, <b>XDISK</b>, <b>ALL </b>and <b>XALL</b>. <br/> Specify which optional activities should be collected by <b>sadc</b>. Some activities are optional to prevent data files from growing too large. The <b>DISK </b>keyword indicates that <b>sadc</b> should collect data for block devices. The <b>INT </b>keyword indicates that <b>sadc</b> should collect data for system interrupts. The <b>IPV6 </b>keyword indicates that IPv6 statistics should be collected by <b>sadc</b>. The <b>POWER </b>keyword indicates that <b>sadc</b> should collect power management statistics. The <b>SNMP </b>keyword indicates that SNMP statistics should be collected by <b>sadc</b>. The <b>ALL </b>keyword is equivalent to specifying all the keywords above and therefore all previous activities are collected.</dd>
<dd>The <b>XDISK </b>keyword is an extension to the <b>DISK</b> one and indicates that partitions and filesystems statistics should be collected by <b>sadc</b> in addition to disk statistics. This option works only with kernels 2.6.25 and later. The <b>XALL</b> keyword is equivalent to specifying all the keywords above (including keyword extensions) and therefore all possible activities are collected.</dd> 
 
<dd>Important note: The activities (including optional ones) saved in an existing data file prevail over those selected with option <b>-S</b>. As a consequence, appending data to an existing data file will result in option <b>-S</b> being ignored.</dd></dl>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print version number then exit.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The <b>sadc</b> command takes into account the following environment variable:</p>
<dl> 
<dt><b>S_TIME_DEF_TIME</b></dt> 
<dd>If this variable exists and its value is <b>UTC </b>then <b>sadc</b> will save its data in UTC time. <b>sadc</b> will also use UTC time instead of local time to determine the current daily data file located in the <i>/var/log/sysstat</i> directory.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>/usr/libexec/sysstat/sadc 1 10 /tmp/datafile</b></dt> 
<dd>Write 10 records of one second intervals to the <i>/tmp/datafile </i>binary file.</dd> 
<dt><b>/usr/libexec/sysstat/sadc -C &quot;Backup Start&quot; /tmp/datafile</b></dt> 
<dd>Insert the comment &quot;Backup Start&quot; into the file <i>/tmp/datafile</i>.  </dd>
</dl> <h2>BUGS</h2>
<p>The <i>/proc</i> filesystem must be mounted for the <b>sadc </b>command to work.</p>
<p>All the statistics are not necessarily available, depending on the kernel version used. <b>sadc</b> assumes that you are using at least a 2.6 kernel.</p>
 <h2>FILES</h2>
<p><i>/var/log/sysstat/saDD</i> <br/> <i>/var/log/sysstat/saYYYYMMDD</i></p>
<p>The standard system activity daily data files and their default location. <i>YYYY </i>stands for the current year, <i>MM </i>for the current month and <i>DD</i> for the current day.</p><p><i>/proc </i>and <i>/sys </i>contain various files with system statistics.</p> <h2>AUTHOR</h2>
<p>Sebastien Godard (sysstat &lt;at&gt; orange.fr)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/8-sa1/">sa1</a></b>(8), <b><a href="/docs/linux/man/8-sa2/">sa2</a></b>(8), <b><a href="/docs/linux/man/1-sadf/">sadf</a></b>(1), <b><a href="/docs/linux/man/5-sysstat/">sysstat</a></b>(5)</p>
<p><i>https://github.com/sysstat/sysstat</i> <br/> <i>https://sysstat.github.io/</i></p>
