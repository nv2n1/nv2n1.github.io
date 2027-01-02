---
title: "jdate(1)"
name: "jdate"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jdate/"
description: "jdate – Show Jalai date"
---

<p>jdate – Show Jalai date</p> <h2>SYNOPSIS</h2>
<pre><code>jdate [arRuhV]... [+OUTPUT_FORMAT][d INPUT_FORMAT;DATE_STRING]</code></pre><h2>DESCRIPTION</h2>
<p>Display the current date and time in the given FORMAT.</p>
<dl> 
<dt><b>-d</b>, <b>--date</b>=<i>FORMAT</i>;STRING</dt> 
<dd>display time described by STRING, not `now'</dd> 
<dt><b>-a</b>, <b>--access</b>=<i>FILE</i></dt> 
<dd>display the last access time of FILE.</dd> 
<dt><b>-r</b>, <b>--reference</b>=<i>FILE</i></dt> 
<dd>display the last modification time of FILE.</dd> 
<dt><b>-j</b>, <b>--jalali</b>=<i>%Y</i>/<i>%m</i>/<i>%d</i></dt> 
<dd>converts a gregorian date to jalali.</dd> 
<dt><b>-g</b>, <b>--gregorian</b>=<i>%Y</i>/<i>%m</i>/<i>%d</i></dt> 
<dd>converts a jalali date to gregorian.</dd> 
<dt><b>-R</b>, <b>--rfc-2822</b></dt> 
<dd>output date and time in RFC 2822 format. Example: Jom, 06 Khor 1390 13:44:56 <b>-0430</b>.</dd> 
<dt><b>-u</b>, <b>--utc</b>, <b>--universal</b></dt> 
<dd>print Coordinated Universal Time.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit.</dd> 
<dt>FORMAT controls the output.</dt> 
<dd>Interpreted sequences are:</dd> 
<dt>%%</dt> 
<dd>a literal %</dd> 
<dt>%a</dt> 
<dd>abbreviated weekday name (e.g., Sun)</dd> 
<dt>%A</dt> 
<dd>full weekday name (e.g., Sunday)</dd> 
<dt>%b</dt> 
<dd>abbreviated month name (e.g., Khor)</dd> 
<dt>%B</dt> 
<dd>full month name (e.g., Khordad)</dd> 
<dt>%c</dt> 
<dd>date and time (e.g., Jome Kho 6 17:18:25 1390)</dd> 
<dt>%C</dt> 
<dd>century; like %Y, except omit last two digits (e.g., 13)</dd> 
<dt>%d</dt> 
<dd>day of month (e.g., 01)</dd> 
<dt>%D</dt> 
<dd>date; same as %Y/%m/%d</dd> 
<dt>%e</dt> 
<dd>day of month, space padded; same as %_d</dd> 
<dt>%E</dt> 
<dd>date and time in Farsi. (utf8)</dd> 
<dt>%F</dt> 
<dd>full date; same as %Y-%m-%d</dd> 
<dt>%h</dt> 
<dd>abbreviated Farsi weekday name in English transliteration (e.g. Jom)</dd> 
<dt>%q</dt> 
<dd>full Farsi weekday name in English transliteration (e.g. Jomeh)</dd> 
<dt>%g</dt> 
<dd>abbreviated Farsi weekday name. (utf8)</dd> 
<dt>%G</dt> 
<dd>full Farsi weekday name. (utf8)</dd> 
<dt>%v</dt> 
<dd>abbreviated Farsi month name. (utf8)</dd> 
<dt>%V</dt> 
<dd>full Farsi month name. (utf8)</dd> 
<dt>%H</dt> 
<dd>hour (00..23)</dd> 
<dt>%I</dt> 
<dd>hour (01..12)</dd> 
<dt>%j</dt> 
<dd>day of year (001..366)</dd> 
<dt>%k</dt> 
<dd>hour (0..23)</dd> 
<dt>%l</dt> 
<dd>hour (1..12)</dd> 
<dt>%m</dt> 
<dd>month (01..12)</dd> 
<dt>%M</dt> 
<dd>minute (00..59)</dd> 
<dt>%n</dt> 
<dd>a newline</dd> 
<dt>%O</dt> 
<dd>AM or PM notation for time in Farsi. (utf8)</dd> 
<dt>%p</dt> 
<dd>either AM or PM; blank if not known</dd> 
<dt>%P</dt> 
<dd>like %p, but lower case</dd> 
<dt>%r</dt> 
<dd>12-hour clock time (e.g., 17:24:04 PM)</dd> 
<dt>%R</dt> 
<dd>24-hour hour and minute; same as %H:%M</dd> 
<dt>%s</dt> 
<dd>seconds since 1970-01-01 00:00:00 UTC</dd> 
<dt>%S</dt> 
<dd>second (00..59)</dd> 
<dt>%t</dt> 
<dd>a tab</dd> 
<dt>%T</dt> 
<dd>time; same as %H:%M:%S</dd> 
<dt>%u</dt> 
<dd>day of week (1..7); 1 is Saturday</dd> 
<dt>%U</dt> 
<dd>week number of year, with Saturday as first day of week (00..53)</dd> 
<dt>%w</dt> 
<dd>day of week (0..6); 0 is Saturday</dd> 
<dt>%W</dt> 
<dd>date representation in Farsi. (utf8)</dd> 
<dt>%x</dt> 
<dd>date representation (e.g., 06/03/90)</dd> 
<dt>%X</dt> 
<dd>time representation in Farsi. (utf8)</dd> 
<dt>%y</dt> 
<dd>last two digits of year (00..99)</dd> 
<dt>%Y</dt> 
<dd>year</dd> 
<dt>%z</dt> 
<dd>+hhmm numeric time zone (e.g., +0330)</dd> 
<dt>%Z</dt> 
<dd>alphabetic time zone abbreviation (e.g., IRST)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>jdate -uR</dt> 
<dd>formats current UTC date and time in RFC2822 format.</dd> 
<dt>jdate '+%Y-%m-%d %H:%M:%S'</dt> 
<dd>formats current local date and time in the above format. e.g. 1390-03-06 21:12:17</dd> 
<dt>jdate --access=foo.bar</dt> 
<dd>displays last access time for file foo.bar</dd> 
<dt>jdate '+%s' --date='%Y/%m/%d-%H:%M:%S;1390/03/06-21:14:17'</dt> 
<dd>displays seconds since epoch (UTC) for local date specified by date string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Ashkan Ghassemi. &lt;ghassemi@ftml.net&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report jdate bugs to &lt;ghassemi@ftml.net&gt;</p>
<p>libjalali home page: &lt;http://savannah.nongnu.org/projects/jcal/&gt;</p> <h2>SEE ALSO</h2>
<p><b>jcal</b>(1), <b>jctime</b>(3), <b>jstrftime</b>(3), <b>jstrptime</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Ashkan Ghassemi.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
