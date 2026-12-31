---

title: "calendar(1)"
name: "calendar"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calendar/"
description: "calendar – reminder service"
---

<p><code>calendar</code> – reminder service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>calendar</code></td> <td>[<code>-abw</code>] [<code>-A</code> <var>num</var>] [<code>-B</code> <var>num</var>] [<code>-l</code> <var>num</var>] [<code>-e</code> <var>num</var>] [<code>-f</code> <var>calendarfile</var>] [<code>-t</code> [[[<var>cc</var>]<var>yy</var>]<var>mm</var>]<var>dd</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>calendar</code> utility checks the current directory or the directory specified by the <code>CALENDAR_DIR</code> environment variable for a file named calendar and displays lines that begin with either today's date or tomorrow's. On Fridays, events on Friday through Monday are displayed.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code> <var>num</var></dt> 
<dd>Print lines from today and next <var>num</var> days (forward, future). Defaults to one (same as -l).</dd> 
<dt><code>-a</code></dt> 
<dd>Process the “calendar” files of all users and mail the results to them. This requires superuser privileges.</dd> 
<dt><code>-B</code> <var>num</var></dt> 
<dd>Print lines from today and previous <var>num</var> days (backward, past).</dd> 
<dt><code>-b</code></dt> 
<dd>Enforce special date calculation mode for Cyrillic calendars.</dd> 
<dt><code>-l</code> <var>num</var></dt> 
<dd>Print lines from today and next <var>num</var> days (forward, future). Defaults to one (same as -A).</dd> 
<dt><code>-e</code> <var>num</var></dt> 
<dd>Print lines from today and next <var>num</var> days, only if today is Friday (forward, future). Defaults to two, which causes <code>calendar</code> to print entries through the weekend on Fridays.</dd> 
<dt><code>-f</code> <var>calendarfile</var></dt> 
<dd>Use <var>calendarfile</var> as the default calendar file. If this file is not accessible, the system-wide default is used.</dd> 
<dt><code>-t</code> [[[<var>cc</var>]<var>yy</var>]<var>mm</var>]<var>dd</var></dt> 
<dd>Act like the specified value is “today” instead of using the current date. If yy is specified, but cc is not, a value for yy between 69 and 99 results in a cc value of 19. Otherwise, a cc value of 20 is used.</dd> 
<dt><code>-w</code></dt> 
<dd>Print day of the week name in front of each event.</dd>
</dl>
<p>To handle calendars in your national code table you can specify “LANG=&lt;locale_name&gt;” in the calendar file as early as possible. To handle national Easter names in the calendars, “Easter=&lt;national_name&gt;” (for Catholic Easter) or “Paskha=&lt;national_name&gt;” (for Orthodox Easter) can be used.</p>
<p>A special locale name exists: ‘utf-8’. Specifying “LANG=utf-8” indicates that the dates will be read using the C locale, and the descriptions will be encoded in UTF-8. This is usually used for the distributed calendar files. The “CALENDAR” variable can be used to specify the style. Only ‘Julian’ and ‘Gregorian’ styles are currently supported. Use “CALENDAR=” to return to the default (Gregorian).</p>
<p>To enforce special date calculation mode for Cyrillic calendars you should specify “LANG=&lt;local_name&gt;” and “BODUN=&lt;bodun_prefix&gt;” where &lt;local_name&gt; can be ru_RU.UTF-8, uk_UA.UTF-8 or by_BY.UTF-8.</p>
<p>Note that the locale is reset to the user's default for each new file that is read. This is so that locales from one file do not accidentally carry over into another file.</p>
<p>Other lines should begin with a month and day. They may be entered in almost any format, either numeric or as character strings. If proper locale is set, national months and weekdays names can be used. A single asterisk (‘*’) matches every month. A day without a month matches that day of every week. A month without a day matches the first of that month. Two numbers default to the month followed by the day. Lines with leading tabs default to the last entered date, allowing multiple line specifications for a single date. “Easter” (may be followed by a positive or negative integer) is Easter for this year. “Paskha” (may be followed by a positive or negative integer) is Orthodox Easter for this year. Weekdays may be followed by “-4” <code>...</code> “+5” (aliases last, first, second, third, fourth) for moving events like “the last Monday in April”.</p>
<p>By convention, dates followed by an asterisk (‘*’) are not fixed, i.e., change from year to year.</p>
<p>Day descriptions start after the first &lt;tab&gt; character in the line; if the line does not contain a &lt;tab&gt; character, it isn't printed out. If the first character in the line is a &lt;tab&gt; character, it is treated as the continuation of the previous description.</p>
<p>The calendar file is preprocessed by <a href="/docs/linux/man/1-cpp/">cpp</a>(1), allowing the inclusion of shared files such as company holidays or meetings. If the shared file is not referenced by a full pathname, <a href="/docs/linux/man/1-cpp/">cpp</a>(1) searches in the current (or home) directory first, and then in the directory /etc/calendar, and finally in /usr/share/calendar. Empty lines and lines protected by the C commenting syntax (<code>/* ... */</code>) are ignored.</p>
<p>Some possible calendar entries (a <b>\t</b> sequence denotes a &lt;tab&gt; character):</p> <pre>LANG=C
Easter=Ostern

#include &lt;calendar.usholiday&gt;
#include &lt;calendar.birthday&gt;

6/15<b>\t</b>June 15 (if ambiguous, will default to month/day).
Jun. 15<b>\t</b>June 15.
15 June<b>\t</b>June 15.
Thursday<b>\t</b>Every Thursday.
June<b>\t</b>Every June 1st.
15 *<b>\t</b>15th of every month.

May Sun+2<b>\t</b>second Sunday in May (Muttertag)
04/SunLast<b>\t</b>last Sunday in April,
<b>\t</b>summer time in Europe
Easter<b>\t</b>Easter
Ostern-2<b>\t</b>Good Friday (2 days before Easter)
Paskha<b>\t</b>Orthodox Easter</pre> <h2>FILES</h2>
<dl> 
<dt>calendar</dt> 
<dd>File in current directory.</dd> 
<dt>~/.calendar</dt> 
<dd>Directory in the user's home directory (which <code>calendar</code> changes into, if it exists).</dd> 
<dt>~/.calendar/calendar</dt> 
<dd>File to use if no calendar file exists in the current directory.</dd> 
<dt>~/.calendar/nomail</dt> 
<dd><code>calendar</code> will not send mail if this file exists.</dd> 
<dt>calendar.all</dt> 
<dd>International and national calendar files.</dd> 
<dt>calendar.birthday</dt> 
<dd>Births and deaths of famous (and not-so-famous) people.</dd> 
<dt>calendar.canada</dt> 
<dd>Canadian holidays.</dd> 
<dt>calendar.christian</dt> 
<dd>Christian holidays (should be updated yearly by the local system administrator so that roving holidays are set correctly for the current year).</dd> 
<dt>calendar.computer</dt> 
<dd>Days of special significance to computer people.</dd> 
<dt>calendar.croatian</dt> 
<dd>Croatian calendar.</dd> 
<dt>calendar.discord</dt> 
<dd>Discordian calendar (all rites reversed).</dd> 
<dt>calendar.fictional</dt> 
<dd>Fantasy and fiction dates (mostly LOTR).</dd> 
<dt>calendar.french</dt> 
<dd>French calendar.</dd> 
<dt>calendar.german</dt> 
<dd>German calendar.</dd> 
<dt>calendar.history</dt> 
<dd>Miscellaneous history.</dd> 
<dt>calendar.holiday</dt> 
<dd>Other holidays (including the not-well-known, obscure, and <i>really</i> obscure).</dd> 
<dt>calendar.judaic</dt> 
<dd>Jewish holidays (should be updated yearly by the local system administrator so that roving holidays are set correctly for the current year).</dd> 
<dt>calendar.music</dt> 
<dd>Musical events, births, and deaths (strongly oriented toward rock 'n' roll).</dd> 
<dt>calendar.nz</dt> 
<dd>New Zealand calendar.</dd> 
<dt>calendar.openbsd</dt> 
<dd>OpenBSD related events.</dd> 
<dt>calendar.pagan</dt> 
<dd>Pagan holidays, celebrations and festivals.</dd> 
<dt>calendar.russian</dt> 
<dd>Russian calendar.</dd> 
<dt>calendar.space</dt> 
<dd>Cosmic history.</dd> 
<dt>calendar.uk</dt> 
<dd>UK calendar.</dd> 
<dt>calendar.ushistory</dt> 
<dd>U.S. history.</dd> 
<dt>calendar.usholiday</dt> 
<dd>U.S. holidays.</dd> 
<dt>calendar.world</dt> 
<dd>World wide calendar.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-at/">at</a>(1), <a href="/docs/linux/man/1-cal/">cal</a>(1), <a href="/docs/linux/man/1-cpp/">cpp</a>(1), <a href="/docs/linux/man/1-mail/">mail</a>(1), <a href="/docs/linux/man/8-cron/">cron</a>(8)</p> <h2>STANDARDS</h2>
<p>The <code>calendar</code> program previously selected lines which had the correct date anywhere in the line. This is no longer true: the date is only recognized when it occurs at the beginning of a line.</p> <h2>COMPATIBILITY</h2>
<p>The <code>calendar</code> command will only display lines that use a &lt;tab&gt; character to separate the date and description, or that begin with a &lt;tab&gt;. This is different than in previous releases.</p>
<p>The Fl t flag argument syntax is from the original FreeBSD <code>calendar</code> program.</p>
<p>The <code>-l</code> and <code>-e</code> flags are Debian-specific enhancements. Option <code>-e</code> used to be called <code>-w</code> in Debian, but this option is now used differently by upstream. Also, the original <code>calendar</code> program did not accept <code>0</code> as an argument to the <code>-A</code> flag.</p>
<p>Using ‘utf-8’ as a locale name is a Debian-specific enhancement.</p> <h2>HISTORY</h2>
<p>A <code>calendar</code> command appeared in Version 7 AT&amp;T UNIX.</p> <h2>BUGS</h2>
<p><code>calendar</code> doesn't handle all Jewish holidays or moon phases.</p>
