---
title: "pal(1)"
name: "pal"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pal/"
description: "pal – calendar with events"
---

<p>pal – calendar with events</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>pal </b><i>[options]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>pal</b> is a command‐line calendar utility. It displays a <b><a href="/docs/linux/man/1-cal/">cal</a>(1)</b>‐like calendar and events specified in text files.</p>
 <h2>OPTIONS</h2>
<p>The following options are provided by <b>pal</b>:</p>
<dl> 
<dt><b>-d <i>date</i><b></b></b></dt> 
<dd>Show events on the given date. Valid formats for <i>date</i> include: dd, mmdd, yyyymmdd, 'yesterday', 'today', 'tomorrow', 'n days away', 'n days ago', first two letters of weekday, 'next ' followed by first two letters of weekday, 'last ' followed by first two letters of weekday, '1 Jan 2000', 'Jan 1 2000'.</dd> 
<dt><b>-r <i>n</i><b></b></b></dt> 
<dd>Display events occurring in the next <i>n</i> days (counting today). By default, <i>n</i> is 0 and no events are displayed. For example, using <i>-r 1</i> makes <b>pal</b> display events occurring today. If <b>-d</b> is used too, the range is relative to <i>date</i> instead of the current date.</dd> 
<dt><b>-r <i>p</i><b>-</b><i>n</i><b></b></b></dt> 
<dd>Display a list of events occurring in the past <i>p</i> days (not counting today) and the next <i>n</i> days (counting today). For example <i>-r 1-1</i> will show yesterday's and today's events. If <b>-d</b> is used too, the range is relative to <i>date</i> instead of the current date.</dd> 
<dt><b>-s <i>regex</i><b></b></b></dt> 
<dd>Search for any occurrences of an event matching the regular expression (<i>regex</i>) occurring in the range of dates specified with <b>-r</b>. This command searches both the event description and the type of event (specified at the top of a calendar file). This search is case insensitive.</dd> 
<dt><b>-x <i>n</i><b></b></b></dt> 
<dd>Expunge events that are <i>n</i> or more days old if they do not occur again in the future. <b>pal</b> will not expunge events from the calendars loaded from <i>/usr/share/pal</i>; even if you are root and you have added events to the calendars that are not recurring. When <b>-x</b> is used with <b>-v</b>, the events that are expunged will be displayed.</dd> 
<dt><b>-c <i>n</i><b></b></b></dt> 
<dd>Display a calendar with <i>n</i> lines (default: 5).</dd> 
<dt><b>-f <i>file</i><b></b></b></dt> 
<dd>Load <i>file</i> instead of <i>~/.pal/pal.conf</i>.</dd> 
<dt><b>-u <i>username</i><b></b></b></dt> 
<dd>Load /home/<i>username</i>/.pal/pal.conf instead of <i>~/.pal/pal.conf</i>.</dd> 
<dt><b>-p <i>palfile</i><b></b></b></dt> 
<dd>Override the .pal files loaded from pal.conf. This will only load <i>palfile</i>. For convenience, if <i>palfile</i> is a relative path, pal looks for the file relative from <i>~/.pal/</i>, if not found, it tries relative to <i>/usr/share/pal/</i>, if not found it tries relative to your current directory. (This behavior might change in the future.) Using an absolute path will work as you expect it to.</dd> 
<dt><b>-m</b></dt> 
<dd>Manage events interactively. Events can be added, modified and deleted with this interface.</dd> 
<dt><b>--color</b></dt> 
<dd>Force use of colors, regardless of terminal type.</dd> 
<dt><b>--nocolor</b></dt> 
<dd>Do not use colors, regardless of terminal type.</dd> 
<dt><b>--mail</b></dt> 
<dd>Generates output readable by sendmail by adding &quot;From:&quot; and &quot;Subject:&quot; fields and forcing <b>--nocolor</b>. For example, you could mail yourself a reminder of the upcoming events in the next week with <b>pal --mail -r 7 | sendmail username</b>. Note: For the calendar to appear correctly, make sure your email client is using a fixed width font.</dd> 
<dt><b>--html</b></dt> 
<dd>Generates a HTML calendar suitable for display on a web page. It does not generate a complete HTML document so that you can add your website's header and footer around the calendar. The number of months shown on the calendar can be adjusted with <b>-c</b>. You will need to use Cascading Style Sheets (CSS) to change how the calendar appears; if you do not use a style sheet, the calendar will not have any borders. See <i>/usr/share/doc/pal/examples/example.css</i> for an example style. SECURITY NOTE: If you set up pal so it is being executed server‐side, it is recommended that you do not allow web page visitors to directly change the parameters sent to pal. Allowing users to pass strange parameters (such as extremely long ones) can be a security risk.</dd> 
<dt><b>--latex</b></dt> 
<dd>Generates a LaTeX source for a calendar that can be used to generate a printer‐friendly DVI (run &quot;pal --latex &gt; file.tex; latex file.tex&quot;), PostScript or PDF (run &quot;pal --latex &gt; file.tex; pdflatex file.tex&quot;). The number of months shown on the calendar can be adjusted with <b>-c</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help message.  </dd>
</dl> <h2>EVENT DESCRIPTIONS</h2>
<dl> 
<dt><b>Years since year YYYY</b></dt> 
<dd>pal will replace !YYYY! (where YYYY is a year) with the current year minus YYYY. This feature is particularly useful for birthdays. For example, the event text for a birthday could be: John Doe was born on this day in 1990. He is !1990! years old.</dd> 
<dt><b>Sort by time</b></dt> 
<dd>If events have a time in the event description, pal will sort these events by time. The time in the event description must be of the format <i>h:mm</i> or <i>hh:mm</i> (where <i>hh</i> is 0-23). If an event has more than one time in the event description, pal will sort the event by the first time. Events that do not have times in them are shown before all the events that do have times. Events without times are sorted in the order that they are loaded in pal.conf.   </dd>
</dl> <h2>FILE FORMATS</h2>
<p>Unless <b>-f</b> or <b>-u</b> is used, <b>pal</b> looks for (or tries to create if it doesn't exist) a configuration file named <i>~/.pal/pal.conf</i>. <b>pal.conf</b> contains settings for <b>pal</b> and a list other files that contain events to be displayed on the calendar. The file formats for <b>pal.conf</b> and the <b>event</b> <b>files</b> are described below.</p>
<dl> 
<dt><b>pal.conf</b></dt> 

</dl> <dl> 
<dt><b>file <i>filename</i> [ <i>(color)</i> ]</b></dt> 
<dd>Loads an <b>event file</b> named <i>filename</i>. If <i>filename</i> isn't found in <i>~/.pal</i>, <b>pal</b> will look for it in <i>/usr/share/pal</i>. The color parameter is optional, it will display the events in the file with the given color. Valid colors: black, red, green, yellow, blue, magenta, cyan, white</dd> 
<dt><b>file_hide <i>filename</i> [ <i>(color)</i> ]</b></dt> 
<dd>Loads an <b>event file</b> name <i>filename</i>. These events are not indicated in the calendar that is printed, but they are displayed when the <i>-r</i> argument is used. If <i>filename</i> isn't found in <i>~/.pal</i>, <b>pal</b> will look for it in <i>/usr/share/pal</i>. The color parameter is optional, it will display the events in the file with the given color. Valid colors: black, red, green, yellow, blue, magenta, cyan, white</dd> 
<dt><b>event_color <i>color</i></b></dt> 
<dd>The default color used for events. Valid colors: black, red, green, yellow, blue, magenta, cyan, white</dd> 
<dt><b>week_start_monday</b></dt> 
<dd>If this keyword is defined, the calendar weeks start on Monday instead of Sunday.</dd> 
<dt><b>date_fmt <i>string</i></b></dt> 
<dd>Changes how dates are displayed when the <b>-r</b> <b>-d</b> or <b>-s</b> arguments are used. <i>string</i> can be a date format string that follows the format used by <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b>. Type <b>man strftime</b> for more information. <i>string</i> is set to <b>%a %e %b %Y</b> by default (example: Sun 8 Aug 2010).</dd> 
<dt><b>reverse_order</b></dt> 
<dd>Display all event listings in descending order.</dd> 
<dt><b>hide_event_type</b></dt> 
<dd>Hide the event type (shown in before a ':') when listing events. The event type is defined at the top of the file that the event is found in.</dd> 
<dt><b>cal_on_bottom</b></dt> 
<dd>Display calendar at the end of the output.</dd> 
<dt><b>no_columns</b></dt> 
<dd>Display calendar in one column instead of two.</dd> 
<dt><b>compact_list</b></dt> 
<dd>List events that are shown when using -r in a more compact form.</dd> 
<dt><b>compact_date_fmt</b></dt> 
<dd>Format for the date displayed when compact_list is used. See date_fmt for more information.</dd> 
<dt><b>default_range <i>range</i></b></dt> 
<dd>If you get tired of always using -r, you can set the default value for -r here. See the information on -r above to see possible values for <i>range</i>. Note: Remember that this will affect what is displayed when -d and -s are used too.</dd>
</dl> 
<p><b>Event Files</b></p>
<p>Event files are ASCII or UTF-8 text files (usually with a .pal ending) that define events for <b>pal</b> to show. Example event files can be found in <i>/usr/share/pal</i>. The first line in these files indicate settings that apply to all of the events in the file. The first line starts with two characters that should be used in the calendar that <b>pal</b> displays. A longer description of the kinds of events in the file follows the two characters. This description will be displayed when the <b>-r</b> argument is used. All other lines in the file are in the format <i>date</i> <i>event</i>. <i>date</i> defines when the event occurs and <i>event</i> is a string that describes the event. Below is a description of the different strings that can be used with <i>date</i>:</p><dl> 
<dt><b>Events that occur only once</b></dt> 
<dd>Use the format <i>yyyymmdd</i>.</dd> 
<dt><b>Daily events</b></dt> 
<dd>The format <i>DAILY</i> can be used for an event that happens every day.</dd> 
<dt><b>Weekly events</b></dt> 
<dd>The format <i>MON</i>, <i>TUE</i>, <i>WED</i>, <i>THU</i>, <i>FRI</i>, <i>SAT</i> and <i>SUN</i> can be used for an event that happens every week.</dd> 
<dt><b>Monthly events</b></dt> 
<dd>Use the format <i>000000dd</i>.</dd> 
<dt><b>Annual events</b></dt> 
<dd>Use the format <i>0000mmdd</i>.</dd> 
<dt><b>Annual: Events that occur on the Nth day of a month.</b></dt> 
<dd>Use the format <i>*mmnd</i>. Where <i>d</i> is the day (1 = Sunday, 7 = Saturday). Example: *1023 (10=Oct; 2=&quot;second&quot;; 3=Tuesday ==&gt; Second Tuesday in October, every year).</dd> 
<dt><b>Monthly: Events that occur on the Nth day of a month.</b></dt> 
<dd>Use the format <i>*00nd</i>. Where <i>d</i> is the day (1 = Sunday, 7 = Saturday). Example: *0023 (2=&quot;second&quot;; 3=Tuesday ==&gt; Second Tuesday of every month).</dd> 
<dt><b>Annual: Events that occur on a certain last day of a month</b></dt> 
<dd>Use the format <i>*mmLd</i>. Example: *10L3 (10=Oct; L=Last; 3=Tuesday ==&gt; Last Tuesday in October). This is useful for some holidays.</dd> 
<dt><b>Monthly: Events that occur on a certain last day of a month</b></dt> 
<dd>Use the format <i>*00Ld</i>. Example: *00L3 (3=Tuesday ==&gt; Last Tuesday of every month).</dd> 
<dt><b>Todo events</b></dt> 
<dd>The format <i>TODO</i> can be used for an event that always happens on the day that you run pal. This enables you to use pal to keep track of items in your todo list(s).</dd> 
<dt><b>Easter related events</b></dt> 
<dd>Use the format <i>Easter</i> for Easter Sunday. Use the format <i>Easter+nnn</i> for events that occur <i>nnn</i> days after Easter. Use the format <i>Easter‐nnn</i> for events that occur <i>nnn</i> days before easter.</dd> 
<dt><b>Recurring events with start and end dates</b></dt> 
<dd>If a recurring event has a starting date and an ending date, you can use the date format <i>DATE:START:END</i> where <i>DATE</i> is a recurring date format above. <i>START</i> and <i>END</i> are dates in the yyyymmdd format that specify the starting and ending date of the recurring event. <i>START</i> and <i>END</i> dates are inclusive. For example, if an event happens every Wednesday in October 2010, you could use this format: <i>WED:20101001:20101031</i></dd> 
<dt><b>Bi-weekly, Bi-annual, etc. events</b></dt> 
<dd>If a recurring event does only occurs every Nth occurence, you can add a <i>/N</i> to the event of the date string for that event. A start date must be specified. For example, a bi-monthly event that occurs on the first of the month can be specified as <i>00000001/2:20000101</i>.</dd>
</dl> 
 <h2>INTERNATIONALIZATION AND LOCALIZATION</h2>
<p>The calendar files that pal uses must be ASCII encoded or UTF-8 encoded text files (ASCII is a subset of UTF-8). UTF-8 enables the calendar files to work on any system regardless of the default encoding scheme. When pal prints text, it converts the UTF-8 characters into the local encoding for your system. If pal does not display international characters and you are using a UTF-8 calendar file, check to make sure that your locale is set correctly. You can see your locale settings by running &quot;locale&quot;. You can see the character set that pal is using for output by running pal with &quot;-v&quot;. If pal does not have a translation for your language and you are interested in creating a translation, see the po/README file that is distributed with the source code for pal.</p>

 <h2>FILES</h2>
<p><i>~/.pal/pal.conf</i>: Contains configuration information for <b>pal</b> and a list of .pal text files that contain events.</p>
<p><i>/etc/pal.conf</i>: This pal.conf file is copied to ~/.pal/pal.conf when a user runs pal for the first time.</p>
<p><i>/usr/share/pal</i>: Contains several calendar files for <b>pal</b>.</p>
 <h2>BUGS</h2>
<p>Bugs may be reported via <i>http://palcal.sourceforge.net/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-strftime/">strftime</a>(3), <a href="/docs/linux/man/1-cal/">cal</a>(1), <a href="/docs/linux/man/7-regex/">regex</a>(7)</p>
 <h2>SIMILAR PROGRAMS</h2>
<p><b>pal</b> is similar to BSD's <b>calendar</b> program and GNU's more complex <b>gcal</b> program.</p>
 <h2>AUTHORS</h2>
<p>Scott Kuhl</p>
