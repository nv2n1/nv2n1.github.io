---
title: "birthday(1)"
name: "birthday"
section: "1"
letter: "b"
url: "/docs/linux/man/1-birthday/"
description: "birthday – warn about upcoming birthdays and other events"
---

<p>birthday – warn about upcoming birthdays and other events</p> <h2>SYNOPSIS</h2>
<pre><code>birthday [-w|-c] [-f file] [-W defwarn] [-M maxwarn] [-m minwarn] [-l lines] [-p weeks] [-d total] [-i width] [-L]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>birthday</b> command reads a file, by default <i>~/.birthdays</i>, else $XDG_CONFIG_HOME<i>/.birthdays</i> (if set), else <i>~/.config/.birthdays</i>, which gives a list of events in the near future (see section <b>FILE FORMAT</b> for details). It can then produce either a list of events which are coming up within the next few weeks, or a text-based calendar with a few lines for each day.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>Display a list of upcoming events. This is the default.</dd> 
<dt><b>-c</b></dt> 
<dd>Display a calendar, designed to be piped to <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1).</dd> 
<dt><b>-f </b><i>file</i></dt> 
<dd>Read the events from <i>file</i> rather than <i>~/.birthdays.</i> If <i>file</i> is a single hyphen, read the events from the standard input (usually the terminal).  </dd>
</dl> <h3>List Options</h3>
<dl> 
<dt><b>-W </b><i>warn</i></dt> 
<dd>Warn <i>warn</i> days in advance, for entries that have no <b>w</b> flag (see <b>FILE FORMAT</b>). If this switch is not specified, it defaults to 21 days.</dd> 
<dt><b>-M </b><i>max</i></dt> 
<dd>Warn at most <i>max</i> days in advance. This overrides any flag given in the file.</dd> 
<dt><b>-m </b><i>min</i></dt> 
<dd>Warn at least <i>min</i> days in advance. This overrides any flag given in the file.</dd> 
<dt><b>-L</b></dt> 
<dd>Also output the day and name of month after the number of days hence.  </dd>
</dl> <h3>Calendar Options</h3>
<dl> 
<dt><b>-l </b><i>lines</i></dt> 
<dd>Print <i>lines</i> lines for every day.</dd> 
<dt><b>-p </b><i>weeks</i></dt> 
<dd>Print <i>weeks</i> weeks on every page of the calendar. If set to <i>0</i>, the default, disables page breaks.</dd> 
<dt><b>-d </b><i>days</i></dt> 
<dd>Print the calendar for up to <i>days</i> days in advance.</dd> 
<dt><b>-i </b><i>width</i></dt> 
<dd>Print the calendar <i>width</i> characters wide. This affects the length of the lines separating each day, and the point at which events will be word-wrapped.  </dd>
</dl> <h2>FILE FORMAT</h2>
<p>Each line beginning with a hash sign, `<b>#</b>', is a comment and will be ignored. Lines beginning with an ampersand, `<b>&amp;</b>', are directives. Currently there is only one such directive, <b>&amp;include</b> <i>file</i>, which reads in a seperate file from your <i>.birthdays</i> file. <i>file</i> should be given with an absolute path, which should not use the tilde notation to specify your home directory.</p>
<p>Any other line specifies the name of a person or event, followed by an equals sign and a date (<i>DD/MM</i>, <i>DD/MM/YY</i> or <i>DD/MM/YYYY</i>, where the form <i>DD/MM/YY</i> is assumed to give a date in the 20th century and is now deprecated), and finally some extra options. These options are:</p>
<dl> 
<dt><b>bd</b></dt> 
<dd>This line is a birthday (the default). The year, if given, should be when the person was born. A line designated as a birthday will produce output like <b>Erin has a birthday in 3 days' time</b> or <b>Jemima is 3 in 2 weeks' time</b>.</dd> 
<dt><b>ann</b></dt> 
<dd>This line is an anniversary. The year, if given, should be the year in which the thing happened, producing output like <b>Pen exploded 3 years ago tomorrow</b> given a line such as <b>Pen exploded=12/09/93 ann</b>.</dd> 
<dt><b>ev</b></dt> 
<dd>This line is an event of some sort. If a year is given, the text will be displayed in that year only; otherwise, it will be displayed every year. The remaining time is simply appended to the text; for instance, the input <b>Easter=7/4/1996 ev</b> would give rise to the text <b>Easter in 1 week's time</b>.</dd> 
<dt><b>w</b><i>n</i></dt> 
<dd>Warn <i>n</i> days in advance of the date, rather than the default of 21 days or the number given with the <b>-W</b> flag.</dd> 
<dt><b>to</b><i>date</i></dt> 
<dd>The event lasts until <i>date</i>, which should be in the same format as for the date of the event.</dd> 
<dt><b>for</b><i>days</i></dt> 
<dd>The event lasts for <b>days</b> days.  </dd>
</dl> <h2>DATE SPECIFICATION</h2>
<p>The file format documented here handles dates in a couple of slightly non-standard ways. Firstly, the dates are given in British format of <i>DD/MM/YYYY</i>, as opposed to the more normal US format <i>MM/DD/YYYY</i>.</p>
<p>Secondly, dates with a two-digit year are assumed to be in the 20th century (19<i>xx</i>), rather than taking the standard convention of assuming all two-digit years less than 70 are in the 21st century. This is for reasons of compatibility with older data files, since many people have birthdays before 1970, and the program was written before I came across the Y2K issues. :-( You should probably avoid this format.</p>
 <h2>EXAMPLE</h2>
<p>Joe Blow=25/04/1974</p>
 <h2>FILES</h2>
<dl> 
<dt><i>~/.birthdays</i></dt> 
<dd>Your default birthdays file.  </dd> 
<dt>$XDG_CONFIG_HOME<i>/.birthdays</i> (<i>~/.config/.birthdays</i>)</dt> 
<dd>Tried if the above doesn't exist.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cal/">cal</a></b>(1)</p>
 <h2>BUGS</h2>
<p>Both the &quot;features&quot; in the <b>DATE SPECIFICATION</b> section could be construed as bugs, and are mostly present for backwards compatibility.</p>
<p>The calendar mode should be a seperate program.</p>
<p>The program cannot warn more than one year in advance of anything.</p>
 <h2>AUTHOR</h2>
<p>Andy Mortimer &lt;andy.mortimer@zetnet.co.uk&gt;</p>
