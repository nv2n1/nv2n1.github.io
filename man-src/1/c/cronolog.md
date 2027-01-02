---
title: "cronolog(1)"
name: "cronolog"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cronolog/"
description: "cronolog – write log messages to log files named according to a template"
---

<p>cronolog – write log messages to log files named according to a template</p>
 <h2>SYNOPSIS</h2>
<pre><code>cronolog [OPTION]... template</code></pre><h2>DESCRIPTION</h2>
<p><b>cronolog</b> is a simple program that reads log messages from its input and writes them to a set of output files, the names of which are constructed using <b>template</b> and the current date and time. The template uses the same format specifiers as the Unix <b><a href="/docs/linux/man/1-date/">date</a></b>(1) command (which are the same as the standard C strftime library function).</p>
<p>Before writing a message <b>cronolog</b> checks the time to see whether the current log file is still valid and if not it closes the current file, expands the template using the current date and time to generate a new file name, opens the new file (creating missing directories on the path of the new log file as needed unless the program is compiled with -DDONT_CREATE_SUBDIRS) and calculates the time at which the new file will become invalid.</p>
<p><b>cronolog</b> is intended to be used in conjunction with a Web server, such as Apache to split the access log into daily or monthly logs. For example the Apache configuration directives:</p>
<p> <br/> TransferLog &quot;|/usr/bin/cronolog /www/logs/%Y/%m/%d/access.log&quot; <br/> ErrorLog &quot;|/usr/bin/cronolog /www/logs/%Y/%m/%d/errors.log&quot;</p>
<p>would instruct Apache to pipe its access and error log messages into separate copies of cronolog, which would create new log files each day in a directory hierarchy structured by date, i.e. on 31 December 1996 messages would be written to</p>
<p> <br/> /www/logs/1996/12/31/access.log <br/> /www/logs/1996/12/31/errors.log</p>
<p>after midnight the files</p>
<p> <br/> /www/logs/1997/01/01/access.log <br/> /www/logs/1997/01/01/errors.log</p>
<p>would be used, with the directories 1997, 1997/01 and 1997/01/01 being created if they did not already exist. (Note that prior to version 1.2 Apache did not allow a program to be specified as the argument of the ErrorLog directive.)</p>
 <h2>Options</h2>
<p><b>cronolog</b> accepts the following options and arguments:</p>
<dl> 
<dt>-H <i>NAME</i></dt> 
 
<dt>--hardlink=<i>NAME</i></dt> 
<dd>maintain a hard link from <i>NAME</i> to the current log file.</dd> 
<dt>-S <i>NAME</i></dt> 
 
<dt>--symlink=<i>NAME</i></dt> 
 
<dt>-l <i>NAME</i></dt> 
 
<dt>--link=<i>NAME</i></dt> 
<dd>maintain a symbolic link from <i>NAME</i> to the current log file.</dd> 
<dt>-P <i>NAME</i></dt> 
 
<dt>--prev-simlink=<i>NAME</i></dt> 
<dd>maintain a symbolic link from <i>NAME</i> to the previous log file. Requires that the <b>--symlink</b> option is specified, as cronolog renames the current link to the name specified for the previous link.</dd> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>print a help message and then exit.</dd> 
<dt>-p <i>PERIOD</i></dt> 
 
<dt>--period=<i>PERIOD</i></dt> 
<dd>specifies the period explicitly as an optional digit string followed by one of units: <b>seconds</b>, <b>minutes</b>, <b>hours</b>, <b>days</b>, <b>weeks</b> or <b>months</b>. The count cannot be greater than the number of units in the next larger unit, i.e. you cannot specify &quot;120 minutes&quot;, and for seconds, minutes and hours the count must be a factor of the next higher unit, i.e you can specify 1, 2, 3, 4, 5, 6, 10, 15, 20 or 30 minutes but not say 7 minutes.</dd> 
<dt>-d <i>PERIOD</i></dt> 
 
<dt>--delay=<i>PERIOD</i></dt> 
<dd>specifies the delay from the start of the period before the log file is rolled over. For example specifying (explicitly or implicitly) a period of 15 minutes and a delay of 5 minutes results in the log files being rotated at five past, twenty past, twentyfive to and ten to each hour. The delay cannot be longer than the period.</dd> 
<dt>-o</dt> 
 
<dt>--once-only</dt> 
<dd>create single output log from template, which is not rotated.</dd> 
<dt>-x FILE</dt> 
 
<dt>--debug=<i>FILE</i></dt> 
<dd>write debug messages to <i>FILE</i> or to the standard error stream if <i>FILE</i> is &quot;-&quot;. (See the README file for more details.)</dd> 
<dt>-s TIME</dt> 
 
<dt>--start-time=<i>TIME</i></dt> 
<dd>pretend that the starting time is <i>TIME</i> (for debugging purposes). <i>TIME should be something like DD MONTH YYYY HH:MM:SS (the day and</i> month are reversed if the american option is specified). If the seconds are omitted then they are taken as zero and if the hours and minutes are omitted then the time of day is taken as 00:00:00 (i.e. midnight). The day, month and year can be separated by spaces, hyphens (-) or solidi (/).</dd> 
<dt>-a</dt> 
 
<dt>--american</dt> 
<dd>Interprete the date part of the starting time the American way (month then day).</dd> 
<dt>-e</dt> 
 
<dt>--european</dt> 
<dd>Interprete the date part of the starting time the European way (day then month). This is the default.</dd> 
<dt>-v</dt> 
 
<dt>--version</dt> 
<dd>print version information and exit.</dd>
</dl> <h2>Template format</h2>
<p>Each character in the template represents a character in the expanded filename, except for date and time format specifiers, which are replaced by their expansion. Format specifiers consist of a `%' followed by one of the following characters:</p>
<dl> 
<dt>%</dt> 
<dd>a literal % character</dd> 
<dt>n</dt> 
<dd>a new-line character</dd> 
<dt>t</dt> 
<dd>a horizontal tab character</dd>
</dl>
<p>Time fields:</p>
<dl> 
<dt>H</dt> 
<dd>hour (00..23)</dd> 
<dt>I</dt> 
<dd>hour (01..12)</dd> 
<dt>p</dt> 
<dd>the locale's AM or PM indicator</dd> 
<dt>M</dt> 
<dd>minute (00..59)</dd> 
<dt>S</dt> 
<dd>second (00..61, which allows for leap seconds)</dd> 
<dt>X</dt> 
<dd>the locale's time representation (e.g.: &quot;15:12:47&quot;)</dd> 
<dt>Z</dt> 
<dd>time zone (e.g. GMT), or nothing if the time zone cannot be determined</dd>
</dl>
<p>Date fields:</p>
<dl> 
<dt>a</dt> 
<dd>the locale's abbreviated weekday name (e.g.: Sun..Sat)</dd> 
<dt>A</dt> 
<dd>the locale's full weekday name (e.g.: Sunday .. Saturday)</dd> 
<dt>b</dt> 
<dd>the locale's abbreviated month name (e.g.: Jan .. Dec)</dd> 
<dt>B</dt> 
<dd>the locale's full month name, (e.g.: January .. December)</dd> 
<dt>c</dt> 
<dd>the locale's date and time (e.g.: &quot;Sun Dec 15 14:12:47 GMT 1996&quot;)</dd> 
<dt>d</dt> 
<dd>day of month (01 .. 31)</dd> 
<dt>j</dt> 
<dd>day of year (001 .. 366)</dd> 
<dt>m</dt> 
<dd>month (01 .. 12)</dd> 
<dt>U</dt> 
<dd>week of the year with Sunday as first day of week (00..53, where week 1 is the week containing the first Sunday of the year)</dd> 
<dt>W</dt> 
<dd>week of the year with Monday as first day of week (00..53, where week 1 is the week containing the first Monday of the year)</dd> 
<dt>w</dt> 
<dd>day of week (0 .. 6, where 0 corresponds to Sunday)</dd> 
<dt>x</dt> 
<dd>locale's date representation (e.g. today in April in Britain: &quot;13/04/97&quot;)</dd> 
<dt>y</dt> 
<dd>year without the century (00 .. 99)</dd> 
<dt>Y</dt> 
<dd>year with the century (1970 .. 2038)</dd>
</dl>
<p>Other specifiers may be available depending on the C library's implementation of the <b>strftime</b> function.</p> <h2>SEE ALSO</h2>
<p><b>apache</b>(1m) <b><a href="/docs/linux/man/1-date/">date</a></b>(1) <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5)</p>
<p>More information and the latest version of <b>cronolog</b> can be obtained from</p>
<p> <br/> http://www.ford-mason.co.uk/resources/cronolog/</p>
<p>If you have any suggestions, bug reports, fixes, or enhancements, please mail them to the author.</p> <h3>More about Apache</h3>
<p>Documentation for the Apache http server is available from</p>
<p> <br/> http://www.apache.org</p> <h2>FUTURE DIRECTIONS</h2>
<p>The functionality of <b>cronolog</b> could be built into Apache, thus saving the overhead of having a process per log stream and that of transferring data from the server process to the cronolog process. The main complication is handling the case where multiple log streams are written to the same file (template), for example where different virtual servers write to the same set of log files.</p> <h2>AUTHOR</h2>
<p>Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt;</p>
<p><b>cronolog</b> is based on a program called <b>rotatelogs</b> by Ben Laurie, which is packaged with the Apache web server.</p>
<p>The symbolic link option was suggested by Juergen Lesny.</p>
