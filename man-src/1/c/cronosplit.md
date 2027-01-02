---
title: "cronosplit(1)"
name: "cronosplit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cronosplit/"
description: "cronosplit – split log files into cronolog-compatible files"
---

<p>cronosplit – split log files into cronolog-compatible files</p> <h2>SYNOPSIS</h2>
<pre><code>cronosplit --template=TEMPLATE [--print-invalid] [--help] [--version] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>cronosplit</b> is a simple program that reads lines from a set of input log files, which must be in <i>Common Log Format</i> or <i>NCSA Combined/XLF/ELF Format</i> and write each lines to an output files, the name of which is constructed using the <b>template</b> specified and timestamp from the the line. The template uses the same format specifiers as the Unix <b><a href="/docs/linux/man/1-date/">date</a></b>(1) command (which are the same as the standard C strftime library function).</p> <h2>Options</h2>
<p><b>cronosplit</b> accepts the following options and arguments:</p>
<dl> 
<dt>--template=<i>TEMPLATE</i></dt> 
<dd>specifies the template for the output log files (using the format specifiers described below).</dd> 
<dt>--print-invalid</dt> 
<dd>print invalid log file entries to the standard error stream.</dd> 
<dt>--utime</dt> 
<dd>update modification time of output file according to last parsed log entry.</dd> 
<dt>--verbose</dt> 
<dd>print additional status messages to the standard error stream.</dd> 
<dt>--debug</dt> 
<dd>print debug messages to the standard error stream.</dd> 
<dt>--help</dt> 
<dd>print a help message and then exit.</dd> 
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
<dd>locale's date representation (e.g. today in Britain: &quot;12/04/96&quot;)</dd> 
<dt>y</dt> 
<dd>year without the century (00 .. 99)</dd> 
<dt>Y</dt> 
<dd>year with the century (1970 .. 2038)</dd>
</dl>
<p>Other specifiers may be available depending on the C library's implementation of the <b>strftime</b> function.</p> <h2>SEE ALSO</h2>
<p><b>apache</b>(1m) <b>cronolog</b>(1m) <b><a href="/docs/linux/man/1-date/">date</a></b>(1) <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) <b><a href="/docs/linux/man/5-environ/">environ</a></b>(5)</p>
<p>More information and the latest version of <b>cronolog</b> and <b>cronosplit</b> can be obtained from</p>
<p> <br/> http://www.ford-mason.co.uk/resources/cronolog/</p>
<p>If you have any suggestions, bug reports, fixes, or enhancements, please mail them to the author.</p> <h3>More about Apache</h3>
<p>Documentation for the Apache http server is available from</p>
<p> <br/> http://www.apache.org</p> <h2>AUTHOR</h2>
<p>Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt;</p>
<p><b>cronosplit</b> is based on a script called <b>splitlog</b> by Roy Fielding, which is part of the <b>wwwstat</b> package.</p>
