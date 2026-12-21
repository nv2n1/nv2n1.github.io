---

title: "ncal(1)"
name: "ncal"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncal/"
description: "cal, ncal – displays a calendar and the date of Easter"
---

<p><code>cal</code>, <code>ncal</code> – displays a calendar and the date of Easter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cal</code></td> <td>[<code>-3hjy</code>] [<code>-A</code> <var>number</var>] [<code>-B</code> <var>number</var>] [[<var>month</var>] <var>year</var>]</td> </tr>
</table><table> <tr> <td><code>cal</code></td> <td>[<code>-3hj</code>] [<code>-A</code> <var>number</var>] [<code>-B</code> <var>number</var>] <code>-m</code> <var>month</var> [<var>year</var>]</td> </tr>
</table><table> <tr> <td><code>ncal</code></td> <td>[<code>-3bhjJpwySM</code>] [<code>-A</code> <var>number</var>] [<code>-B</code> <var>number</var>] [<code>-W</code> <var>number</var>] [<code>-s</code> <var>country_code</var>] [[<var>month</var>] <var>year</var>]</td> </tr>
</table><table> <tr> <td><code>ncal</code></td> <td>[<code>-Jeo</code>] [<code>-A</code> <var>number</var>] [<code>-B</code> <var>number</var>] [<var>year</var>]</td> </tr>
</table><table> <tr> <td><code>ncal</code></td> <td>[<code>-CN</code>] [<code>-H</code> <var>yyyy-mm-dd</var>] [<code>-d</code> <var>yyyy-mm</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cal</code> utility displays a simple calendar in traditional format and <code>ncal</code> offers an alternative layout, more options and the date of Easter. The new format is a little cramped but it makes a year fit on a 25x80 terminal. If arguments are not specified, the current month is displayed.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Turns off highlighting of today.</dd> 
<dt><code>-J</code></dt> 
<dd>Display Julian Calendar, if combined with the <code>-o</code> option, display date of Orthodox Easter according to the Julian Calendar.</dd> 
<dt><code>-e</code></dt> 
<dd>Display date of Easter (for western churches).</dd> 
<dt><code>-j</code></dt> 
<dd>Display Julian days (days one-based, numbered from January 1).</dd> 
<dt><code>-m</code> <var>month</var></dt> 
<dd>Display the specified <var>month</var>. If <var>month</var> is specified as a decimal number, appending ‘<code>f</code>’ or ‘<code>p</code>’ displays the same month of the following or previous year respectively.</dd> 
<dt><code>-o</code></dt> 
<dd>Display date of Orthodox Easter (Greek and Russian Orthodox Churches).</dd> 
<dt><code>-p</code></dt> 
<dd>Print the country codes and switching days from Julian to Gregorian Calendar as they are assumed by <code>ncal</code>. The country code as determined from the local environment is marked with an asterisk.</dd> 
<dt><code>-s</code> <var>country_code</var></dt> 
<dd>Assume the switch from Julian to Gregorian Calendar at the date associated with the <var>country_code</var>. If not specified, <code>ncal</code> tries to guess the switch date from the local environment or falls back to September 2, 1752. This was when Great Britain and her colonies switched to the Gregorian Calendar.</dd> 
<dt><code>-w</code></dt> 
<dd>Print the number of the week below each week column.</dd> 
<dt><code>-y</code></dt> 
<dd>Display a calendar for the specified year. This option is implied when a year but no month are specified on the command line.</dd> 
<dt><code>-3</code></dt> 
<dd>Display the previous, current and next month surrounding today.</dd> 
<dt><code>-1</code></dt> 
<dd>Display only the current month. This is the default.</dd> 
<dt><code>-A</code> <var>number</var></dt> 
<dd>Months to add after. The specified number of months is added to the end of the display. This is in addition to any date range selected by the <code>-y</code>, <code>-3</code>, or <code>-1</code> options. For example, “<code>cal -y -B2 -A2</code>” shows everything from November of the previous year to February of the following year. Negative numbers are allowed, in which case the specified number of months is subtracted. For example, “<code>cal -y -B-6</code>” shows July to December. And “<code>cal -A11</code>” simply shows the next 12 months.</dd> 
<dt><code>-B</code> <var>number</var></dt> 
<dd>Months to add before. The specified number of months is added to the beginning of the display. See <code>-A</code> for examples.</dd> 
<dt><code>-C</code></dt> 
<dd>Completely switch to <code>cal</code> mode. For <code>cal</code> like output only, use <code>-b</code> instead.</dd> 
<dt><code>-d</code> <var>yyyy-mm</var></dt> 
<dd>Use <var>yyyy-mm</var> as the current date (for debugging of date selection).</dd> 
<dt><code>-H</code> <var>yyyy-mm-dd</var></dt> 
<dd>Use <var>yyyy-mm-dd</var> as the current date (for debugging of highlighting).</dd> 
<dt><code>-M</code></dt> 
<dd>Weeks start on Monday.</dd> 
<dt><code>-S</code></dt> 
<dd>Weeks start on Sunday.</dd> 
<dt><code>-W</code> <var>number</var></dt> 
<dd>First week of the year has at least <var>number</var> days.</dd> 
<dt><code>-b</code></dt> 
<dd>Use oldstyle format for ncal output.</dd>
</dl>
<p>A single parameter specifies the year (1–9999) to be displayed; note the year must be fully specified: “<code>cal 89</code>” will <i>not</i> display a calendar for 1989. Two parameters denote the month and year; the month is either a number between 1 and 12, or a full or abbreviated name as specified by the current locale. Month and year default to those of the current system clock and time zone (so “<code>cal -m 8</code>” will display a calendar for the month of August in the current year).</p>
<p>Not all options can be used together. For example the options <code>-y</code>, <code>-3</code>, and <code>-1</code> are mutually exclusive. If inconsistent options are given, the later ones take precedence over the earlier ones.</p>
<p>A year starts on January 1.</p>
<p>Highlighting of dates is disabled if stdout is not a tty.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-calendar/">calendar</a>(3), <a href="/docs/linux/man/3-strftime/">strftime</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>cal</code> utility is compliant with the X/Open System Interfaces option of the IEEE Std 1003.1-2008 (“POSIX.1”) specification.</p>
<p>The flags [<code>-3hyJeopw</code>], as well as the ability to specify a month name as a single argument, are extensions to that specification.</p>
<p>The week number computed by <code>-w</code> is compliant with the ISO 8601 specification.</p> <h2>HISTORY</h2>
<p>A <code>cal</code> command appeared in Version 1 AT&amp;T UNIX. The <code>ncal</code> command appeared in FreeBSD 2.2.6. The output of the <code>cal</code> command is supposed to be bit for bit compatible to the original Unix <code>cal</code> command, because its output is processed by other programs like CGI scripts, that should not be broken. Therefore it will always output 8 lines, even if only 7 contain data. This extra blank line also appears with the original <code>cal</code> command, at least on Solaris 8</p> <h2>AUTHORS</h2>
<p>The <code>ncal</code> command and manual were written by Wolfgang Helbig &lt;<a href="mailto:helbig@FreeBSD.org">helbig@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The assignment of Julian–Gregorian switching dates to country codes is historically naive for many countries.</p>
<p>Not all options are compatible and using them in different orders will give varying results.</p>
<p>It is not possible to display Monday as the first day of the week with <code>cal</code>.</p>
