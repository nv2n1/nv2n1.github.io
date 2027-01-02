---
title: "dateutils.dround(1)"
name: "dateutils-dround"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dateutils-dround/"
description: "dateround – Round DATE/TIME to the next occurrence of RNDSPEC."
---

<p>dateround – Round DATE/TIME to the next occurrence of RNDSPEC.</p> <h2>SYNOPSIS</h2>
<pre><code>dateround [OPTION]... [DATE/TIME] RNDSPEC...</code></pre><h2>DESCRIPTION</h2>
<p>Round DATE/TIME to the next occurrence of RNDSPEC.</p>
<p>If DATE/TIME is omitted a stream of date/times is read from stdin.</p>
<p>DATE/TIME can also be one of the following specials <br/> - `now' interpreted as the current (UTC) time stamp <br/> - `time' the time part of the current (UTC) time stamp <br/> - `today' the current date (according to UTC) <br/> - `tomo[rrow]' tomorrow's date (according to UTC) <br/> - `y[ester]day' yesterday's date (according to UTC)</p>
<p>1. RNDSPECs can be month names (Jan, Feb, ...), weekday names (Sun, Mon, ...), <br/> numerals suffixed with y, q, mo, d, bd, h, m, or s, possibly prefixed with <br/> a dash (`-`) to indicate the rounding direction is downwards.</p>
<p>2. Suffixed RNDSPECs may additionally be prefixed with a slash (`/`) to <br/> indicate that rounding to a multiple of RNDSPEC is desired. <br/> Co-class rounding.</p>
<p>In the first case, rounding affects the named element in the specified date or date/time and more significant elements by setting this element to the specified value and adjusting the more significant elements such that the result is greater (younger) or equal to the input (or strictly greater when -n|--next is given) for positive values, and less (older) or equal (unless -n|--next is given) for named elements that are prefixed with dash (`-`). In either case, less significant elements, e.g. subdivisions of the named element and their subdivisions are left unchanged.</p>
<p> <br/> That is dateround 2019-01-28T12:04:00 +6 <br/> will yield 2019-02-06T12:04:00</p>
<p> <br/> Similarly dateround -n 2019-01-28T12:04:00 -- -Oct <br/> will yield 2018-10-28T12:04:00</p>
<p>In the second case, rounding is more like rounding decimal fractions to negative infinity. The time axis is partitioned by multiples of the named element, and the oldest date or datetime is returned that is greater (younger) (or equal if -n|--next is omitted) than the specified date or date/time, when rounding down (`-` prefix) the oldest date or datetime is returned that is less (older) than the specified date or datetime.</p>
<p> <br/> That is dateround 2019-01-28T12:04:00 /1y <br/> will yield 2020-01-01T00:00:00</p>
<p> <br/> Similarly dateround 2019-01-28T12:04:00 /-30m <br/> will yield 2019-01-28T12:00:00</p>
<p>The superdivision of years are millennia, i.e. there's 1000 years, 500 biennia, 100 decades, etc. in a millennium.</p>
<p>Multiple RNDSPECs are evaluated left to right.</p>
<p>Note that rounding isn't commutative, e.g. 	dateround 2012-03-01 Sat Sep -&gt; 2012-09-03 vs. 	dateround 2012-03-01 Sep Sat -&gt; 2012-09-01</p>
<p>Note that non-numeric strings prefixed with a `-' conflict with the command line options and a separating `--' has to be used.</p>

<p>Recognized <i>OPTION</i>s:</p>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version and exit</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Suppress message about date/time and duration parser errors and fix-ups. The default is to print a warning or the fixed up value and return error code 2.</dd> 
<dt><b><b>-f</b>, <b>--format</b>=<i>STRING</i></b></dt> 
<dd>Output format. This can either be a specifier string (similar to strftime()'s FMT) or the name of a calendar.</dd> 
<dt><b><b>-i</b>, <b>--input-format</b>=<i>STRING</i>...</b></dt> 
<dd>Input format, can be used multiple times. Each date/time will be passed to the input format parsers in the order they are given, if a date/time can be read successfully with a given input format specifier string, that value will be used.</dd> 
<dt><b><b>-b</b>, <b>--base</b>=<i>DT</i></b></dt> 
<dd>For underspecified input use DT as a fallback to fill in missing fields. Also used for ambiguous format specifiers to position their range on the absolute time line. Must be a date/time in ISO8601 format. If omitted defaults to the current date/time.</dd> 
<dt><b><b>-e</b>, <b>--backslash-escapes</b></b></dt> 
<dd>Enable interpretation of backslash escapes in the output and input format specifier strings.</dd> 
<dt><b><b>-S</b>, <b>--sed-mode</b></b></dt> 
<dd>Copy parts from the input before and after a matching date/time. Note that all occurrences of date/times within a line will be processed.</dd> 
<dt><b><b>-E</b>, <b>--empty-mode</b></b></dt> 
<dd>Empty lines that cannot be parsed.</dd> 
<dt><b><b>--locale</b>=<i>LOCALE</i></b></dt> 
<dd>Format results according to LOCALE, this would only affect month and weekday names.</dd> 
<dt><b><b>--from-locale</b>=<i>LOCALE</i></b></dt> 
<dd>Interpret dates on stdin or the command line as coming from the locale LOCALE, this would only affect month and weekday names as input formats have to be specified explicitly.</dd> 
<dt><b><b>--from-zone</b>=<i>ZONE</i></b></dt> 
<dd>Interpret dates on stdin or the command line as coming from the time zone ZONE.</dd> 
<dt><b><b>-z</b>, <b>--zone</b>=<i>ZONE</i></b></dt> 
<dd>Convert dates printed on stdout to time zone ZONE, default: UTC.</dd> 
<dt><b><b>-n</b>, <b>--next</b></b></dt> 
<dd>Always round to a different date or time.</dd>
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
 <h2>SPECIFYING DURATIONS</h2>
<p>Some tools (&quot;dateadd&quot;, &quot;dateseq&quot;) need durations as their input. Durations are generally incompatible with input formats as specified by &quot;-i|--input-format&quot; and (at the moment) the input syntax is fixed.</p>
<p>The general format is &quot;+-Nunit&quot; where &quot;+&quot; or &quot;-&quot; is the sign, &quot;N&quot; a number, and &quot;unit&quot; the unit as discussed below.</p>
<p>Units:</p>
<pre>  s  seconds
  m  minutes
  h  hours
  rs real-life seconds, as in including leap  transitions</pre>

<pre>  d  days
  b  business days
  mo months
  y  years</pre>
<p>For historical reasons, we used to accept &quot;m&quot; in the context of date-only input as a qualifier for months. As of 0.4.4, this is no longer the case.</p>
 <h2>EXAMPLES</h2>
<pre>  $ dateround 2012-03-01 2
  2012-03-02
  $</pre>

<pre>  $ dateround -n 2012-03-01 1
  2012-04-01
  $</pre>

<pre>  $ dateround 17:05:00 5m
  17:05:00
  $ dateround 17:04:00 /5m
  17:05:00
  $</pre>

<pre>  $ dateround -n 17:04:00 4m
  18:04:00
  $ dateround -n 17:04:00 /1m
  17:05:00
  $</pre> <h2>AUTHOR</h2>
<p>Written by Sebastian Freundt &lt;freundt@fresse.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://github.com/hroptatyr/dateutils/issues</p>

 <h2>SEE ALSO</h2>
<p>The full documentation for <b>dateround</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>dateround</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info (dateutils)dateround</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
