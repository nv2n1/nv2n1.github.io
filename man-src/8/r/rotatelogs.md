---
title: "rotatelogs(8)"
name: "rotatelogs"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rotatelogs/"
description: "rotatelogs – Piped logging program to rotate Apache logs"
---

<p>rotatelogs – Piped logging program to rotate Apache logs</p>
 <h2>SYNOPSIS</h2>
<pre><code>rotatelogs [ -l ] [ -L linkname
    ] [ -p program ] [ -f ] [ -D ] [ -t ] [
    -v ] [ -e ] [ -c ] [ -n number-of-files ]
    logfile rotationtime|filesize(B|K|M|G) [ offset
    ]</code></pre><h2>SUMMARY</h2>
<p><b>rotatelogs</b> is a simple program for use in conjunction with Apache's piped logfile feature. It supports rotation based on a time interval or maximum size of the log.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Causes the use of local time rather than GMT as the base for the interval or for <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> formatting with size-based rotation.</dd> 
<dt><b>-L</b> <i>linkname</i></dt> 
 
<dt><b>-p</b> <i>program</i></dt> 
<dd>If given, <b>rotatelogs</b> will execute the specified program every time a new log file is opened. The filename of the newly opened file is passed as the first argument to the program. If executing after a rotation, the old log file is passed as the second argument. <b>rotatelogs</b> does not wait for the specified program to terminate before continuing to operate, and will not log any error code returned on termination. The spawned program uses the same stdin, stdout, and stderr as rotatelogs itself, and also inherits the environment.</dd> 
<dt><b>-f</b></dt> 
<dd>Causes the logfile to be opened immediately, as soon as <b>rotatelogs</b> starts, instead of waiting for the first logfile entry to be read (for non-busy sites, there may be a substantial delay between when the server is started and when the first request is handled, meaning that the associated logfile does not &quot;exist&quot; until then, which causes problems from some automated logging tools)</dd> 
<dt><b>-D</b></dt> 
<dd>Creates the parent directories of the path that the log file will be placed in if they do not already exist. This allows <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> formatting to be used in the path and not just the filename.</dd> 
<dt><b>-t</b></dt> 
<dd>Causes the logfile to be truncated instead of rotated. This is useful when a log is processed in real time by a command like tail, and there is no need for archived data. No suffix will be added to the filename, however format strings containing '%' characters will be respected.</dd> 
<dt><b>-T</b></dt> 
<dd>Causes all but the initial logfile to be truncated when opened. This is useful when the format string contains something that will loop around, such as the day of the month. Available in 2.4.56 and later.</dd> 
<dt><b>-v</b></dt> 
<dd>Produce verbose output on STDERR. The output contains the result of the configuration parsing, and all file open and close actions.</dd> 
<dt><b>-e</b></dt> 
<dd>Echo logs through to stdout. Useful when logs need to be further processed in real time by a further tool in the chain.</dd> 
<dt><b>-c</b></dt> 
<dd>Create log file for each interval, even if empty.</dd> 
<dt><b>-n </b><i>number-of-files</i></dt> 
<dd>Use a circular list of filenames without timestamps. This option overwrites log files at startup and during rotation. With -n 3, the series of log files opened would be &quot;logfile&quot;, &quot;logfile.1&quot;, &quot;logfile.2&quot;, then overwriting &quot;logfile&quot;. When this program first opens &quot;logfile&quot;, the file will only be truncated if <b>-t</b> is also provided. Every subsequent rotation will always begin with truncation of the target file. For size based rotation without <b>-t</b> and existing log files in place, this option may result in unintuitive behavior such as initial log entries being sent to &quot;logfile.1&quot;, and entries in &quot;logfile.1&quot; not being preserved even if later &quot;logfile.n&quot; have not yet been used. Available in 2.4.5 and later.</dd> 
<dt><b></b><i>logfile</i></dt> 
 
<dt><b></b><i>rotationtime</i></dt> 
<dd>The time between log file rotations in seconds. The rotation occurs at the beginning of this interval. For example, if the rotation time is 3600, the log file will be rotated at the beginning of every hour; if the rotation time is 86400, the log file will be rotated every night at midnight. (If no data is logged during an interval, no file will be created.)</dd> 
<dt><b></b><i>filesize</i>(B|K|M|G)</dt> 
<dd>The maximum file size in followed by exactly one of the letters <b>B</b> (Bytes), <b>K</b> (KBytes), <b>M</b> (MBytes) or <b>G</b> (GBytes). .PP When time and size are specified, the size must be given after the time. Rotation will occur whenever either time or size limits are reached.</dd> 
<dt><b></b><i>offset</i></dt> 
<dd>The number of minutes offset from UTC. If omitted, zero is assumed and UTC is used. For example, to use local time in the zone UTC -5 hours, specify a value of <b>-300</b> for this argument. In most cases, <b>-l</b> should be used instead of specifying an offset.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre> 
     CustomLog &quot;|bin/rotatelogs /var/log/logfile 86400&quot; common
 </pre>

<p>This creates the files /var/log/logfile.nnnn where nnnn is the system time at which the log nominally starts (this time will always be a multiple of the rotation time, so you can synchronize cron scripts with it). At the end of each rotation time (here after 24 hours) a new log is started.</p>

<pre> 
     CustomLog &quot;|bin/rotatelogs -l /var/log/logfile.%Y.%m.%d 86400&quot; common
 </pre>

<p>This creates the files /var/log/logfile.yyyy.mm.dd where yyyy is the year, mm is the month, and dd is the day of the month. Logging will switch to a new file every day at midnight, local time.</p>

<pre> 
     CustomLog &quot;|bin/rotatelogs /var/log/logfile 5M&quot; common
 </pre>

<p>This configuration will rotate the logfile whenever it reaches a size of 5 megabytes.</p>

<pre> 
     ErrorLog &quot;|bin/rotatelogs /var/log/errorlog.%Y-%m-%d-%H_%M_%S 5M&quot;
 </pre>

<p>This configuration will rotate the error logfile whenever it reaches a size of 5 megabytes, and the suffix to the logfile name will be created of the form <b>errorlog.YYYY-mm-dd-HH_MM_SS</b>.</p>

<pre> 
     CustomLog &quot;|bin/rotatelogs -t /var/log/logfile 86400&quot; common
 </pre>

<p>This creates the file <b>/var/log/logfile</b>, truncating the file at startup and then truncating the file once per day. It is expected in this scenario that a separate process (such as tail) would process the file in real time.</p>

<pre> 
     CustomLog &quot;|bin/rotatelogs -T /var/log/logfile.%d 86400&quot; common
 </pre>

<p>If the server is started (or restarted) on the first of the month, this appends to <b>/var/log/logfile.01</b>. When a log entry is written on the second of the month, <b>/var/log/logfile.02</b> is truncated and new entries will be added to the top. This example keeps approximately 1 months worth of logs without external maintenance.</p>
 <h2>PORTABILITY</h2>
<p>The following logfile format string substitutions should be supported by all <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> implementations, see the <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> man page for library-specific extensions.</p>

<dl> 
<dt>• <b>%A</b> - full weekday name (localized)</dt> 
 
<dt>• <b>%a</b> - 3-character weekday name (localized)</dt> 
 
<dt>• <b>%B</b> - full month name (localized)</dt> 
 
<dt>• <b>%b</b> - 3-character month name (localized)</dt> 
 
<dt>• <b>%c</b> - date and time (localized)</dt> 
 
<dt>• <b>%d</b> - 2-digit day of month</dt> 
 
<dt>• <b>%H</b> - 2-digit hour (24 hour clock)</dt> 
 
<dt>• <b>%I</b> - 2-digit hour (12 hour clock)</dt> 
 
<dt>• <b>%j</b> - 3-digit day of year</dt> 
 
<dt>• <b>%M</b> - 2-digit minute</dt> 
 
<dt>• <b>%m</b> - 2-digit month</dt> 
 
<dt>• <b>%p</b> - am/pm of 12 hour clock (localized)</dt> 
 
<dt>• <b>%S</b> - 2-digit second</dt> 
 
<dt>• <b>%U</b> - 2-digit week of year (Sunday first day of week)</dt> 
 
<dt>• <b>%W</b> - 2-digit week of year (Monday first day of week)</dt> 
 
<dt>• <b>%w</b> - 1-digit weekday (Sunday first day of week)</dt> 
 
<dt>• <b>%X</b> - time (localized)</dt> 
 
<dt>• <b>%x</b> - date (localized)</dt> 
 
<dt>• <b>%Y</b> - 4-digit year</dt> 
 
<dt>• <b>%y</b> - 2-digit year</dt> 
 
<dt>• <b>%Z</b> - time zone name</dt> 
 
<dt>• <b>%%</b> - literal `%'</dt> 

</dl>
