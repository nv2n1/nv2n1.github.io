---
title: "dateutils.dsort(1)"
name: "dateutils-dsort"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dateutils-dsort/"
description: "datesort – Sort contents of FILE chronologically."
---

<p>datesort – Sort contents of FILE chronologically.</p> <h2>SYNOPSIS</h2>
<pre><code>datesort [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Sort contents of FILE chronologically. If FILE is omitted read from stdin.</p>
<p>The first date/time value per line is the sort key. Dates without times account for a smaller value than any date/time on the same day. Times without dates account for a smaller value than any date or date/time. If a line contains no dates or times or date/times it is sorted towards the front.</p>

<p>Recognized <i>OPTION</i>s:</p>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version and exit</dd> 
<dt><b><b>-i</b>, <b>--input-format</b>=<i>STRING</i>...</b></dt> 
<dd>Input format, can be used multiple times. Each date/time will be passed to the input format parsers in the order they are given, if a date/time can be read successfully with a given input format specifier string, that value will be used.</dd> 
<dt><b><b>-b</b>, <b>--base</b>=<i>DT</i></b></dt> 
<dd>For underspecified input use DT as a fallback to fill in missing fields. Also used for ambiguous format specifiers to position their range on the absolute time line. Must be a date/time in ISO8601 format. If omitted defaults to the current date/time.</dd> 
<dt><b><b>-e</b>, <b>--backslash-escapes</b></b></dt> 
<dd>Enable interpretation of backslash escapes in the input format specifier strings.</dd> 
<dt><b><b>--from-locale</b>=<i>LOCALE</i></b></dt> 
<dd>Interpret dates on stdin or the command line as coming from the locale LOCALE, this would only affect month and weekday names as input formats have to be specified explicitly.</dd> 
<dt><b><b>--from-zone</b>=<i>ZONE</i></b></dt> 
<dd>Interpret dates on stdin or the command line as coming from the time zone ZONE.</dd> 
<dt><b><b>-r</b>, <b>--reverse</b></b></dt> 
<dd>Reverse the sort order.</dd> 
<dt><b><b>-u</b>, <b>--unique</b></b></dt> 
<dd>Print at most one line per date/time value.</dd>
</dl> <h2>FORMAT SPECS</h2>
<p>Format specs in dateutils are similar to posix' strftime().</p>
<p>However, due to a broader range of supported calendars dateutils must employ different rules.</p>
<p>Date specs:</p>
<pre>  %a  The abbreviated weekday name
  %A  The full weekday name
  %_a The weekday name shortened to a single character (MTWRFAS)
  %b  The abbreviated month name
  %B  The full month name
  %_b The month name shortened to a single character (FGHJKMNQUVXZ)
  %c  The count of the weekday within the month (range 00 to 05)
  %C  The count of the weekday within the year (range 00 to 53)
  %d  The day of the month, 2 digits (range 00 to 31)
  %D  The day of the year, 3 digits (range 000 to 366)
  %F  Equivalent to %Y-%m-%d (ymd's canonical format)
  %g  ISO week date year without the century (range 00 to 99)
  %G  ISO week date year including the century
  %j  Equivalent to %D
  %m  The month in the current calendar (range 00 to 12)
  %Q  The quarter of the year (range Q1 to Q4)
  %q  The number of the quarter (range 01 to 04)
  %s  The number of seconds since the Epoch.
  %u  The weekday as number (range 01 to 07, Sunday being 07)
  %U  The week count,  day of week is Sun (range 00 to 53)
  %V  The ISO week count,  day of week is Mon (range 01 to 53)
  %w  The weekday as number (range 00 to 06, Sunday being 00)
  %W  The week count,  day of week is Mon (range 00 to 53)
  %y  The year without a century (range 00 to 99)
  %Y  The year including the century
  %_y The year shortened to a single digit
  %Z  The zone offset in hours and minutes (HH:MM) with
      a preceding sign (+ for offsets east of UTC, - for offsets
      west of UTC)</pre>

<pre>  %Od The day as roman numerals
  %Om The month as roman numerals
  %Oy The two digit year as roman numerals
  %OY The year including the century as roman numerals</pre>

<pre>  %rs In time systems whose Epoch is different from the unix Epoch, this
      selects the number of seconds since then.
  %rY In calendars with years that don't coincide with the Gregorian
      years, this selects the calendar's year.</pre>

<pre>  %dth  The day of the month as an ordinal number, 1st, 2nd, 3rd, etc.
  %mth  The month of the year as an ordinal number, 1st, 2nd, 3rd, etc.</pre>

<pre>  %db The business day of the month (since last month's ultimo)
  %dB Number of business days until this month's ultimo</pre>
<p>Time specs:</p>
<pre>  %H  The hour of the day using a 24h clock, 2 digits (range 00 to 23)
  %I  The hour of the day using a 12h clock, 2 digits (range 01 to 12)
  %M  The minute (range 00 to 59)
  %N  The nanoseconds (range 000000000 to 999999999)
  %p  The string AM or PM, noon is PM and midnight is AM.
  %P  Like %p but in lowercase
  %S  The  (range 00 to 60, 60 is for leap seconds)
  %T  Equivalent to %H:%M:%S</pre>
<p>General specs:</p>
<pre>  %n  A newline character
  %t  A tab character
  %%  A literal % character</pre>
<p>Modifiers:</p>
<pre>  %O  Modifier to turn decimal numbers into Roman numerals
  %r  Modifier to turn units into real units
  %0  Modifier to turn on zero prefixes
  %SPC  Modifier to turn on space prefixes
  %-  Modifier to turn off prefixes altogether
  th  Suffix, read and print ordinal numbers
  b   Suffix, treat days as business days</pre>
<p>By design dates before 1601-01-01 are not supported.</p>
<p>For conformity here is a list of calendar designators and their corresponding format string:</p>
<pre>  ymd     %Y-%m-%d
  ymcw    %Y-%m-%c-%w
  ywd     %rY-W%V-%u
  bizda   %Y-%m-%db
  lilian     n/a
  ldn        n/a
  julian     n/a
  jdn        n/a
  matlab     n/a
  mdn        n/a</pre>
<p>These designators can be used as output format string, moreover, @code{lilian}/@code{ldn} and @code{julian}/@code{jdn} can also be used as input format string.</p>
 <h2>EXAMPLES</h2>
<pre>  $ datesort &lt; &quot;$@{srcdir@}/caev_01.txt&quot;
  2009-06-03 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2009-06-03&quot; nett/GBX=&quot;5.2&quot;
  2010-11-17 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2010-11-17&quot; nett/GBX=&quot;2.85&quot;
  2011-11-16 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2011-11-16&quot; nett/GBX=&quot;3.05&quot;
  2012-06-06 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2012-06-06&quot; nett/GBX=&quot;6.47&quot;
  2013-06-12 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-06-12&quot; nett/GBX=&quot;6.92&quot;
  2013-11-20 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-11-20&quot; nett/GBX=&quot;3.53&quot;
  $</pre>

<pre>  $ datesort &quot;$@{srcdir@}/caev_01.txt&quot;
  2009-06-03 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2009-06-03&quot; nett/GBX=&quot;5.2&quot;
  2010-11-17 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2010-11-17&quot; nett/GBX=&quot;2.85&quot;
  2011-11-16 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2011-11-16&quot; nett/GBX=&quot;3.05&quot;
  2012-06-06 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2012-06-06&quot; nett/GBX=&quot;6.47&quot;
  2013-06-12 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-06-12&quot; nett/GBX=&quot;6.92&quot;
  2013-11-20 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-11-20&quot; nett/GBX=&quot;3.53&quot;
  $</pre>

<pre>  $ datesort -r &lt; &quot;$@{srcdir@}/caev_01.txt&quot;
  2013-11-20 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-11-20&quot; nett/GBX=&quot;3.53&quot;
  2013-06-12 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-06-12&quot; nett/GBX=&quot;6.92&quot;
  2012-06-06 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2012-06-06&quot; nett/GBX=&quot;6.47&quot;
  2011-11-16 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2011-11-16&quot; nett/GBX=&quot;3.05&quot;
  2010-11-17 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2010-11-17&quot; nett/GBX=&quot;2.85&quot;
  2009-06-03 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2009-06-03&quot; nett/GBX=&quot;5.2&quot;
  $</pre>

<pre>  $ datesort -r &quot;$@{srcdir@}/caev_01.txt&quot;
  2013-11-20 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-11-20&quot; nett/GBX=&quot;3.53&quot;
  2013-06-12 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-06-12&quot; nett/GBX=&quot;6.92&quot;
  2012-06-06 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2012-06-06&quot; nett/GBX=&quot;6.47&quot;
  2011-11-16 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2011-11-16&quot; nett/GBX=&quot;3.05&quot;
  2010-11-17 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2010-11-17&quot; nett/GBX=&quot;2.85&quot;
  2009-06-03 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2009-06-03&quot; nett/GBX=&quot;5.2&quot;
  $</pre>

<pre>  $ datesort -u &lt; &quot;$@{srcdir@}/caev_02.txt&quot;
  2009-06-03 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2009-06-03&quot; nett/GBX=&quot;5.2&quot;
  2010-11-17 caev=&quot;XXXX&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2010-11-17&quot;
  2011-11-16 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2011-11-16&quot; nett/GBX=&quot;3.05&quot;
  2012-06-06 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2012-06-06&quot; nett/GBX=&quot;6.47&quot;
  2013-06-12 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-06-12&quot; nett/GBX=&quot;6.92&quot;
  2013-11-20 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-11-20&quot; nett/GBX=&quot;3.53&quot;
  $</pre>

<pre>  $ datesort -u &quot;$@{srcdir@}/caev_02.txt&quot;
  2009-06-03 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2009-06-03&quot; nett/GBX=&quot;5.2&quot;
  2010-11-17 caev=&quot;XXXX&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2010-11-17&quot;
  2011-11-16 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2011-11-16&quot; nett/GBX=&quot;3.05&quot;
  2012-06-06 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2012-06-06&quot; nett/GBX=&quot;6.47&quot;
  2013-06-12 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-06-12&quot; nett/GBX=&quot;6.92&quot;
  2013-11-20 caev=&quot;DVCA&quot; secu=&quot;VOD&quot; exch=&quot;XLON&quot; xdte=&quot;2013-11-20&quot; nett/GBX=&quot;3.53&quot;
  $</pre> <h2>AUTHOR</h2>
<p>Written by Sebastian Freundt &lt;freundt@fresse.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://github.com/hroptatyr/dateutils/issues</p>

 <h2>SEE ALSO</h2>
<p>The full documentation for <b>datesort</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>datesort</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info (dateutils)datesort</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
