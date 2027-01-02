---
title: "rem2ps(1)"
name: "rem2ps"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rem2ps/"
description: "rem2ps – draw a PostScript calendar from Remind output"
---

<p>rem2ps – draw a PostScript calendar from Remind output</p> <h2>SYNOPSIS</h2>
<pre><code>rem2ps [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>rem2ps</b> reads the standard input, which should be the results of running <b>Remind</b> with the <b>-p</b> or <b>-pp</b> option. It emits PostScript code (which draws a calendar) to the standard output.</p>
<p>Although <b>rem2ps</b> will be maintained, no new features will be added to it. Instead, all new development will continue on <b>rem2pdf</b>.</p>
<p>See the section &quot;REM2PS INPUT FORMAT&quot; for details about the <b>-p</b> data. This may be useful if you wish to create other <b>Remind</b> back-ends.</p>
<p>Note that <b>rem2ps</b> does not handle UTF-8 input. If you need to render characters outside the ASCII character set, see <b>rem2pdf</b> instead.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version of <b>rem2ps</b> and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose. This causes <b>rem2ps</b> to print progress messages to the standard error stream. Normally, it is silent.</dd> 
<dt><b>-p file</b></dt> 
<dd>Include the contents of <i>file</i> in the PostScript prologue. This allows you to define procedures, variables etc. which can be used by the <b>PS</b> and <b>PSFILE</b> reminders. You should not include any document structuring comments in your prologue.</dd> 
<dt><b>-l</b></dt> 
<dd>Produce the calendar in landscape mode rather than the default portrait mode.</dd> 
<dt><b>-x</b></dt> 
<dd>When printing the calendar, place the day numbers in the top-left of each day's box. If this option is omitted, the day numbers appear in the top-right.</dd> 
<dt><b>-c</b>[<i>n</i>]</dt> 
<dd>If <i>n</i> is omitted, disables the small calendars for next and previous months which are normally generated. If <i>n</i> is supplied, it can range from 0 to 3, with the following meanings:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Disable small calendars</dd> 
<dt><b>1</b></dt> 
<dd>Place the small calendars at the bottom-right if there is room; otherwise, place them at the top-left.</dd> 
<dt><b>2</b></dt> 
<dd>Place the small calendars at the top-left if there is room; otherwise, place them at the bottom-right.</dd> 
<dt><b>3</b></dt> 
<dd>Place the previous month's small calendar at the top-left and the next month's at the bottom-right if there is room; otherwise, follow <i>n</i>=1. A moment's thought reveals that an option which splits the calendars if there is room and otherwise follows <i>n</i>=2 yields the same results as <i>n</i>=3.</dd>
</dl> <dl> 
<dt><b>-i</b></dt> 
<dd>Use ISO 8859-1 standard encoding for the PostScript fonts. If you do not use this option, the default encoding is used. If you use this option, you probably also need to convert Remind's output (typically UTF-8) to ISO-8859-1 using <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>-e</b></dt> 
<dd>Make the calendar fill the entire page. By default, the calendar is slightly smaller than the page. This allows days with many reminders to &quot;expand&quot; as needed. However, if you don't have days which expand, you can use this option to make all of the boxes slightly bigger. One caveat: If you do use the <b>-e</b> option and one day has many reminders, the calendar may expand off the page, losing some information. Experiment!</dd> 
<dt><b>-m media</b></dt> 
<dd>Set the page size. If you use the -m option, you must specify the media type, which can be one of the following. (Sizes are approximate.)</dd>
</dl> <dl> 
<dt>Letter</dt> 
<dd>8.5 x 11 in.</dd> 
<dt>Legal</dt> 
<dd>8.5 x 14 in.</dd> 
<dt>Ledger</dt> 
<dd>11 x 17 in.</dd> 
<dt>Statement</dt> 
<dd>5.5 x 8.5 in.</dd> 
<dt>Executive</dt> 
<dd>7.5 x 10 in.</dd> 
<dt>A3</dt> 
<dd>29.7 x 42 cm.</dd> 
<dt>A4</dt> 
<dd>21 x 29.7 cm.</dd> 
<dt>A5</dt> 
<dd>14.8 x 21 cm.</dd> 
<dt>B4</dt> 
<dd>25.7 x 36.4 cm.</dd> 
<dt>B5</dt> 
<dd>18.3 x 25.7 cm.</dd> 
<dt>Folio</dt> 
<dd>8.5 x 13 in.</dd> 
<dt>Quarto</dt> 
<dd>8.5 x 10.8 in.</dd> 
<dt>10x14</dt> 
<dd>10 x 14 in.</dd> 
<dt><i>X</i>x<i>Y</i>in</dt> 
<dd><i>X</i> by <i>Y</i> inches, where <i>X</i> and <i>Y</i> can be floating-point numbers.</dd> 
<dt><i>X</i>x<i>Y</i>cm</dt> 
<dd><i>X</i> by <i>Y</i> centimetres, where <i>X</i> and <i>Y</i> can be floating-point numbers.  </dd>
</dl>
<p>Type &quot;rem2ps -m help&quot; for a list of available media. Note that the media type (and all <b>rem2ps</b> options) are case-sensitive. If you don't use the <b>-m</b> option, the media defaults to a compiled-in default - this is usually Letter for North America and A4 for Europe. The &quot;-m help&quot; option will display the compiled-in default.</p> <dl> 
<dt><b>-f</b>[<b>tshed</b>] <i>font</i></dt> 
<dd>Set the font for the calendar title, the small calendars, the day-of-week headings, the calendar entries, and the day numbers, respectively. <i>Font</i> must be the name of a valid PostScript font. The default fonts are equivalent to specifying:</dd>
</dl> 
<pre>	-ftshe Helvetica -fd Helvetica-BoldOblique</pre>
<p>In other words, the heading, entry and small-calendar fonts are set to Helvetica, and the font for the day numbers is set to Helvetica-BoldOblique.</p> <dl> 
<dt><b>-s</b>[<b>thed</b>] <i>size</i></dt> 
<dd>Set the size (in points) of the text for the calendar title, day-of-week headings, the calendar entries, and the day numbers, respectively. <i>Size</i> must be a decimal number. The default sizes are equivalent to specifying:</dd>
</dl> 
<pre>	-sthd 14 -se 8</pre>
<p>In other words, the heading and day numbers are 14-point fonts, and the calendar entries are printed in 8-point text.</p> <dl> 
<dt><b>-b</b> <i>size</i></dt> 
<dd>Set the size of the blank white border in each calendar box to <i>size</i> points. The default border size is 6 points, or 1/12 in.</dd> 
<dt><b>-t</b> <i>size</i></dt> 
<dd>Set the thickness of the black calendar grid lines. The default is 1, for a line thickness of one point (1/72 in.)</dd> 
<dt><b>-o</b>[<b>lrtb</b>] <i>size</i></dt> 
<dd>Set the left, right, top, and/or bottom margins to <i>size</i> points. For this option only, <i>size</i> must be an integer. It represents the margin size in units of 1/72 in. The default margin sizes are 36, for half-inch margins. If you wish to punch holes in the calendar page to insert it into a binder, you may wish to increase the left margin to one inch. In that case, you should also decrease the heading font size to 12 points for good output:</dd>
</dl>

<pre>	# This gives good results for putting into a binder
	rem2ps -ol 72 -sh 12</pre> <h2>USAGE</h2>
<p>To use <b>rem2ps</b>, you should pipe the output of <b>Remind</b> with the <b>-p</b> option to <b>rem2ps</b>, and then send the result to a printer. This is most easily illustrated with examples:</p>

<pre>	remind -p12 /dev/null 1 jan 1994 | rem2ps | lpr -Plaser</pre>
<p>That example creates a blank calendar for the entire year of 1994, and sends it to the printer named &quot;laser.&quot;</p>

<pre>	remind -p ~/.reminders | rem2ps -l -sd 18 &gt; cal.ps</pre>
<p>This reminder creates a calendar for the current month, filling in entries from the reminder file &quot;~/.reminders.&quot; The calendar is produced in landscape mode, with a font size of 18 for the day numbers. The result is put in the PostScript file &quot;cal.ps.&quot;</p> <h2>VARIABLES AVAILABLE TO USER-SUPPLIED POSTSCRIPT CODE</h2>
<p>The following variables are available to <b>PS</b> and <b>PSFILE</b>-type reminders. (This material is duplicated in the <b>Remind</b> manual page.)</p>
<dl> 
<dt>LineWidth</dt> 
<dd>The width of the black grid lines making up the calendar.</dd> 
<dt>Border</dt> 
<dd>The border between the center of the grid lines and the space used to print calendar entries. This border is normally blank space.</dd> 
<dt>BoxWidth and BoxHeight</dt> 
<dd>The width and height of the calendar box, from center-to-center of the black grid lines.</dd> 
<dt>InBoxHeight</dt> 
<dd>The height from the center of the bottom black grid line to the top of the regular calendar entry area. The space from here to the top of the box is used only to draw the day number.</dd> 
<dt>/DayFont, /TitleFont, /EntryFont, /SmallFont and /HeadFont</dt> 
<dd>The fonts used to draw the day numbers, the month and year title, the calendar entries, the small calendars, and the day-of-week headings, respectively.</dd> 
<dt>DaySize, TitleSize, EntrySize and HeadSize</dt> 
<dd>The sizes of the above fonts. (The size of the small calendar font is <i>not</i> defined here.) For example, if you wanted to print the Hebrew date next to the regular day number in the calendar, use:</dd>
</dl>

<pre>	REM PS Border BoxHeight Border sub DaySize sub moveto \
	   /DayFont findfont DaySize scalefont setfont \
	   ([hebday(today())] [hebmon(today())]) show</pre>

<p>Note how /DayFont and DaySize are used.</p>
<p>Note that if you supply PostScript code, it is possible to produce invalid PostScript files. Always test your PostScript thoroughly with a PostScript viewer before sending it to the printer. You should not use any document structuring comments in your PostScript code.</p>
<p>In addition, prior to drawing a calendar page, <b>rem2ps</b> emits the following PostScript code:</p>

<pre>	save (mon) (yr) PreCal restore</pre>
<p>where <i>mon</i> and <i>yr</i> are the month and year of the calendar page. The default <b>PreCal</b> procedure simply pops the arguments and does nothing. However, you can define a <b>PreCal</b> function in your prologue file to do whatever you want - it can draw a background for the entire calendar, for instance.</p>
<p>In the context of the <b>PreCal</b> procedure, the following conditions hold:</p>
<dl> 
<dt>o</dt> 
<dd>The PostScript origin is at the bottom left-hand corner of the page, and PostScript units of 1/72 inch are in effect.</dd> 
<dt>o</dt> 
<dd>The variables MinX, MinY, MaxX and MaxY define the bounding box within which the calendar will be drawn.</dd> 
<dt>o</dt> 
<dd>The font and font-size variables, as well as Border and LineWidth described previously, are valid.</dd>
</dl>
<p>For an example, create a file called &quot;myprolog&quot; whose contents are:</p>

<pre>		/PreCal {
		 /yr exch def
		 /mon exch def
		 /xsiz1 MaxX MinX sub def
		 /ysiz1 MaxY MinY sub def
		 /xsiz xsiz1 MinX sub MinX sub def
		 /ysiz ysiz1 MinY sub MinY sub def
		 xsiz
		 ysiz
		 lt
		 {/len xsiz 1.41 mul def
		  MinX MinX add ysiz1 xsiz1 sub 2 div MinY add MinY add moveto}
		 {/len ysiz 1.41 mul def
		  xsiz1 ysiz1 sub 2 div MinX add MinX add MinY MinY add moveto}
		 ifelse
		 /Helvetica-Bold findfont 1 scalefont setfont
		 mon stringwidth pop
		 ( ) stringwidth pop add
		 yr stringwidth pop add
		 len exch div /len exch def
		 /Helvetica-Bold findfont len scalefont setfont
		 0.95 setgray
		 45 rotate
		 mon show
		 ( ) show
		 yr show
		} bind def</pre>
<p>Use that file with the <b>rem2ps</b> <b>-p</b> option to create calendars with the year and month in large gray letters in the background of the calendar.</p> <h2>REM2PS INPUT FORMAT (-P OPTION)</h2>
<p>The <b>-p</b> option is an older, simpler interchange format used by <b>Remind</b> to communicate with back-ends. New back-ends are encouraged to support the new <b>-pp</b> format preferably, though they are encouraged to support the older <b>-p</b> format as well if the older format contains enough information for them to work properly.</p>
<p><b>Remind -p</b> sends the following lines to standard output. The information is designed to be easily parsed by back-end programs:</p>
<dl> 
<dt><b># translations</b></dt> 
<dd>This line signifies that the next line will be the translation table. The line following <b># translations</b> is a JSON object (on a single line) containing all of the entries of the translation table. Back-ends that are not interested in the translation table can simply read and discard the next line.</dd>
</dl>
<p>If <b>Remind</b> sends data for multiple months, then only the first month will include the translation table.</p>

<dl> 
<dt><b># rem2ps begin</b></dt> 
<dd>This line signifies the start of calendar data. Back-ends can search for it to verify they are being fed correct information.</dd> 
<dt><i>month_name year num_days first_day monday_first</i></dt> 
<dd>On this line, <i>month_name</i> is the name of the month whose calendar information is about to follow. <i>num_days</i> is the number of days in this month. <i>first_day</i> is the weekday of the first day of the month (0 = Sunday, 1 = Monday, 6 = Saturday.) And <i>monday_first</i> is 1 if the <b>-m</b> flag was supplied to <b>Remind</b>, or 0 if it was not. All this information is supplied so back-ends don't need any date calculation facilities. <p>Note that all spaces in <i>month_name</i> will be replaced with underscores. Back-ends should undo this replacement.</p>  </dd> 
<dt><i>sun mon tue wed thu fri sat</i></dt> 
<dd>This line consists of space-separated names of days in whatever language <b>Remind</b> was compiled for. This information can be used by back-ends to annotate calendars, and means they don't have to be created for a specific language. <p>Note that all spaces in day names will be replaced with underscores. Back-ends should undo this replacement.</p> </dd> 
<dt><i>next_mon next_days</i></dt> 
<dd>The name of the next month and the number of days in it.</dd> 
<dt><i>prev_mon prev_days</i></dt> 
<dd>The name of the previous month and the number of days in it. The <i>next_mon</i> and <i>prev_mon</i> lines could be used to generate small inset calendars for the next and previous months.</dd>
</dl>
<p>The remaining data consists of calendar entries, in the following format:</p>
<p><i>yyyy/mm/dd special tag dur time body</i></p>
<p>Here, <i>yyyy</i> is the year, <i>mm</i> is the month (01-12) and <i>dd</i> is the day of the month. Note that the date components are always separated by &quot;/&quot; even if the date separator in <b>Remind</b> has been set to &quot;-&quot;. The consistent use of &quot;/&quot; is designed to ease parsing.</p>
<p><i>special</i> is a string used for &quot;out-of-band&quot; communication with back-ends. If the reminder is a normal reminder, <i>special</i> is &quot;*&quot;. The <b>rem2ps</b> back-end understands the specials <b>PostScript</b> and <b>PSFile</b>. Other back-ends may understand other specials. A back end should <i>silently ignore</i> a reminder with a special it doesn't understand.</p>
<p><i>tag</i> is whatever tag the user provided with the <b>TAG</b> clause, or &quot;*&quot; if no tag was provided. If there is more than one <b>TAG</b> clause, the tags appear in a comma-separated list. For example, the command <b>REM TAG foo TAG bar TAG quux</b> would result in <b>foo,bar,quux</b> in the <i>tag</i> field.</p>
<p><i>dur</i> is the <b>DURATION</b> value in minutes, or &quot;*&quot; if no duration was provided.</p>
<p><i>time</i> is the time of the reminder in minutes past midnight, or &quot;*&quot; if the reminder was not a timed reminder.</p>
<p><i>body</i> is the body of the reminder.</p>
<p>Future versions of <b>Remind</b> may add additional keys to the JSON object. Back-ends <i>must</i> ignore keys they don't recognize.</p>
<p>After a month's worth of reminders have been emitted, <b>Remind</b> emits the line:</p>
<p><b># rem2ps end</b></p>
<p>However, back-ends should keep reading until EOF in case more data for subsequent months is forthcoming.</p>
<p>If you supply the <b>-l</b> option to <b>remind</b>, then reminders may be preceded by a line that looks like this:</p>
<p><b># fileinfo </b><i>lineno filename</i></p>
<p>The word <b>fileinfo</b> is literal; <i>lineno</i> and <i>filename</i> specify the line number and file name of the file containing the reminder. Back-ends that don't care about this information should ignore lines starting with &quot;#&quot; (except, of course, for the # rem2ps lines.)</p> <h2>REM2PS PARTIAL JSON INPUT FORMAT (-PP OPTION)</h2>
<p><b>Remind -pp</b> sends the following lines to standard output. They are designed to be easily parsed, but contain much more information than the old-style <b>remind -p</b> output. The extra information contains a representation of the parsed &quot;REM&quot; statement, which could allow converters to better preserve semantics of a reminder. For example, this format passes enough information to allow a back-end to (in many cases) determine a reminder's recurrence rather than just treating each reminder as a one-off event.</p>
<p>The lines emitted by <b>remind -pp</b> are as follows:</p>
<dl> 
<dt><b># translations</b></dt> 
<dd>This line signifies that the next line will be the translation table. The line following <b># translations</b> is a JSON object (on a single line) containing all of the entries of the translation table. Back-ends that are not interested in the translation table can simply read and discard</dd>
</dl>
<p>If <b>Remind</b> sends data for multiple months, then only the first month will include the translation table.</p>
<dl> 
<dt><b># rem2ps2 begin</b></dt> 
<dd>This line signifies the start of calendar data. Back-ends can search for it to verify they are being fed correct information. Note the &quot;2&quot; after &quot;rem2ps&quot;, which distinguishes this format from the older <b>-p</b> format.</dd> 
<dt><i>month_name year num_days first_day monday_first</i></dt> 
<dd>Same as the <b>-p</b> format</dd> 
<dt><i>sun mon tue wed thu fri sat</i></dt> 
<dd>Same as the <b>-p</b> format</dd> 
<dt><i>next_mon next_days</i></dt> 
<dd>Same as the <b>-p</b> format</dd> 
<dt><i>prev_mon prev_days</i></dt> 
<dd>Same as the <b>-p</b> format</dd>
</dl>
<p><b>CALENDAR ENTRIES</b></p>
<p>The remaining data consists of calendar entries expressed as a JSON object on a single line. Each such line will begin with &quot;{&quot; and will be a well-formed JSON object. The keys that may be present in the JSON object are as follows:</p>
<dl> 
<dt><b>date <i>YYYY-MM-DD</i></b></dt> 
<dd>The <b>date</b> key will <i>always</i> be present; it is the trigger date of the reminder expressed as a string in the format <i>YYYY-MM-DD</i></dd> 
<dt><b>filename <i>f</i></b></dt> 
<dd>The filename in which the reminder was found.</dd> 
<dt><b>lineno <i>n</i></b></dt> 
<dd>The line number within the file on which the reminder was found.</dd> 
<dt><b>lineno_start <i>n</i></b></dt> 
<dd>If a reminder spans multiple lines because of backslash line-continuation, then the <b>lineno</b> entry is the <i>last</i> line of the reminder; the <b>lineno_start</b> entry is the <i>first</i> line. If a reminder does <i>not</i> span multiple lines, then only the <b>lineno</b> entry is present; the <b>lineno_start</b> entry is absent in that case.</dd> 
<dt><b>nonconst_expr 1</b></dt> 
<dd>If the reminder contained a non-constant expression that had to be evaluated to determine the trigger date, this key will be present with the value 1. If this key is present, then it is unsafe for a back-end to rely on recurrence semantics or even the semantics of any part of the parsed reminder, as they may have been computed in a way that cannot be expressed in JSON.</dd> 
<dt><b>if_depth <i>n</i></b></dt> 
<dd>If the reminder is inside one or more IF or ELSE statements, this key will be present and the value will be the number of nested IFs from the top-level to the reminder. Back-ends should be wary of interpreting recurrence semantics of reminders within an IF or ELSE block.</dd> 
<dt><b>passthru <i>special</i></b></dt> 
<dd>If the reminder was a SPECIAL reminder, the <b>passthru</b> key will be present and the value will be the type of SPECIAL (such as SHADE, COLOR, MOON, etc.)</dd> 
<dt><b>tags <i>data</i></b></dt> 
<dd>If any TAG clauses are present, the <b>tags</b> key will be present and consist of a comma-separated list of tags.</dd> 
<dt><b>info { <i>hash</i> }</b></dt> 
<dd>If any INFO clauses are present, the <b>info</b> key will be present. Its value will be a hash of info key-value pairs. Each key is the header from an INFO string, <i>converted to all lower-case</i>. The value is the value from the INFO string.</dd>
</dl> <p>For example, the following REM command:</p>

<pre>        REM INFO &quot;Location: Boardroom&quot; INFO &quot;Summary: None&quot; MSG whatever</pre>
<p>will produce the following <b>info</b> hash:</p>

<pre>        &quot;info&quot; : {
            &quot;location&quot; : &quot;Boardroom&quot;,
            &quot;summary&quot; : &quot;None&quot;
        },</pre> <dl> 
<dt><b>tz <i>zone</i></b></dt> 
<dd>If a non-empty TZ clause was present, this key will contain the time zone name.</dd> 
<dt><b>time <i>t</i></b></dt> 
<dd>If an AT clause was present, this key will contain the time of the AT clause in minutes after midnight <i>in the system default time zone</i>.</dd> 
<dt><b>time_in_tz <i>t</i></b></dt> 
<dd>If a TZ clause was present, this key will contain the time of the AT clause in minutes after midnight <i>in the time zone specified by TZ</i>.</dd> 
<dt><b>tdelta <i>n</i></b></dt> 
<dd>If a time delta (+n after an AT clause) was present, this key contains the delta value in minutes.</dd> 
<dt><b>trep <i>n</i></b></dt> 
<dd>If a time repeat (*n after an AT clause) was present, this key contains the repeat value in minutes.</dd> 
<dt><b>eventduration <i>n</i></b></dt> 
<dd>If a DURATION clause was present, this key contains the event duration in minutes.</dd> 
<dt><b>duration <i>n</i></b></dt> 
<dd>If a DURATION clause was present, this key contains today's duration in minutes. See the <b>remind(1)</b> man page, &quot;MULTI-DAY EVENTS&quot;, for a discussion of duration vs. event duration.</dd> 
<dt><b>eventstart <i>dt</i></b></dt> 
<dd>If an AT clause was present, this key contains the event start time in the format <i>YYYY-MM-DD</i>T<i>HH:MM</i> in the <i>system default time zone</i>.</dd> 
<dt><b>eventstart_in_tz <i>dt</i></b></dt> 
<dd>If a TZ clause was present, this key contains the event start time in the format <i>YYYY-MM-DD</i>T<i>HH:MM</i> in the <i>time zone specified</i> <i>by TZ</i>.</dd> 
<dt><b>back <i>n</i></b></dt> 
<dd>If the reminder contained a &quot;back&quot; clause (-n or --n), this key contains the back value. If the &quot;back&quot; value was -n, the value will be positive; if it was --n, the value will be negative.</dd> 
<dt><b>delta <i>n</i></b></dt> 
<dd>If the reminder contained a &quot;delta&quot; clause (+n or ++n), this key contains the delta value. If the &quot;delta&quot; value was +n, the value will be positive; if it was ++n, the value will be negative.</dd> 
<dt><b>trigbase <i>date</i></b></dt> 
<dd>If the reminder included all of the day, month and year components, then <b>trigbase</b> is the date made from those components, expressed in the format <i>YYYY-MM-DD</i>.</dd> 
<dt><b>rep <i>n</i></b></dt> 
<dd>If the reminder contained a &quot;repeat&quot; clause (*n), this key contains the repeat value.</dd> 
<dt><b>skip <i>type</i></b></dt> 
<dd>If the reminder contained a SKIP, BEFORE or AFTER keyword, then this key will contain that keyword.</dd> 
<dt><b>localomit <i>array</i></b></dt> 
<dd>If the reminder contains a local OMIT keyword, this key will be present. Its value will be an array of English day names that are OMITted.</dd> 
<dt><b>wd <i>array</i></b></dt> 
<dd>If the reminder contains one or more weekdays, this key will be present. Its value will be an array of English day names that are present.</dd> 
<dt><b>d <i>n</i></b></dt> 
<dd>If a day-of-month is present in the reminder specification, this key will be present and its value will be the day number.</dd> 
<dt><b>m <i>n</i></b></dt> 
<dd>If a month is present in the reminder specification, this key will be present and its value will be the month number.</dd> 
<dt><b>y <i>n</i></b></dt> 
<dd>If a year is present in the reminder specification, this key will be present and its value will be the year.</dd> 
<dt><b>until <i>YYYY-MM-DD</i></b></dt> 
<dd>If the reminder contains an UNTIL or THROUGH clause, this key will be present. Its value will be a string of the form YYYY-MM-DD.</dd> 
<dt><b>once 1</b></dt> 
<dd>If the reminder contains a ONCE keyword, this key will be present with a value of 1.</dd> 
<dt><b>scanfrom <i>YYYY-MM-DD</i> or <b>scanfrom</b> <i>-n</i></b></dt> 
<dd>If the reminder contains a SCANFROM keyword, this key will be present and its value will be a string of the form YYYY-MM-DD for an absolute SCANFROM, or a negative integer of the form -n for a relative scanfrom</dd> 
<dt><b>from <i>YYYY-MM-DD</i></b></dt> 
<dd>If the reminder contains a FROM keyword, this key will be present and its value will be a string of the form YYYY-MM-DD.</dd> 
<dt><b>is_todo <i>flag</i></b></dt> 
<dd>If the reminder is a TODO reminder, then <i>flag</i> will be the integer 1. Otherwise, it will be the integer zero.</dd> 
<dt><b>complete_through <i>YYYY-MM-DD</i></b></dt> 
<dd>If the reminder has a COMPLETE-THROUGH date, then this key will be present and its value will be a string of the form YYYY-MM-DD.</dd> 
<dt><b>max_overdue <i>n</i></b></dt> 
<dd>If the reminder has a MAX-OVERDUE clause, then this key will be present and its value will be the integer argument to MAX-OVERDUE.</dd> 
<dt><b>priority <i>n</i></b></dt> 
<dd>The priority of the reminder. Always present; if no PRIORITY keyword is specified, then a reminder has a default priority of 5000.</dd> 
<dt><b>r <i>n</i></b></dt> 
<dd>For a SHADE or COLOR special, the red color component.</dd> 
<dt><b>g <i>n</i></b></dt> 
<dd>For a SHADE or COLOR special, the green color component.</dd> 
<dt><b>b <i>n</i></b></dt> 
<dd>For a SHADE or COLOR special, the blue color component.</dd> 
<dt><b>body <i>body</i></b></dt> 
<dd>The body of the reminder to issue. Always present.</dd> 
<dt><b>calendar_body <i>body</i></b></dt> 
<dd>The text appropriate to include in a calendar. Only present if the original body contains %&quot;...%&quot; sequences and the &quot;q&quot; modifier was used with Remind's &quot;-pp...&quot; flag.</dd> 
<dt><b>plain_body <i>body</i></b></dt> 
<dd>The &quot;plain&quot; body of the reminder with any %&quot;...%&quot; sequences removed. If your back-end is designed to draw a calendar, then it should use the <b>calendar_body</b> if present. If not, then it should use the <b>plain_body</b> if present, and if not, then it should fall back on the <b>body</b>.</dd> 
<dt><b>rawbody <i>raw</i></b></dt> 
<dd>The &quot;raw&quot; body of the reminder, before any expression-pasting or substitution-sequence processing. If the raw body would be the same as the processed body, then this key is not present.</dd>
</dl>
<p>After a month's worth of reminders have been emitted, <b>Remind</b> emits the line:</p>
<p><b># rem2ps2 end</b></p>
<p>However, back-ends should keep reading until EOF in case more data for subsequent months is forthcoming.</p> <h2>REM2PS PURE JSON INPUT FORMAT (-PPP OR -P+ OPTION)</h2>
<p><b>Remind -ppp</b> and <b>remind -p+</b> emit <i>pure JSON</i> output. The format is as follows:</p>
<p><b>Remind</b> outputs a JSON array. Each element of the array is a <i>month descriptor</i> or a <i>week descriptor</i> in the case of <b>remind -p+</b>.</p>
<p>Each descriptor is a JSON object with the following elements:</p>
<dl> 
<dt><b>caltype <i>type</i></b></dt> 
<dd>The calendar type, either <b>monthly</b> or <b>weekly</b>. Older versions of <b>Remind</b> did not include a <b>caltype</b> element, so a missing <b>caltype</b> should be treated as <b>monthly</b>.</dd> 
<dt><b>monthname <i>name</i></b></dt> 
<dd>The name of the month. Present in monthly calendar types only.</dd> 
<dt><b>year <i>yyyy</i></b></dt> 
<dd>The year. Present in monthly calendar types only.</dd> 
<dt><b>daysinmonnth <i>n</i></b></dt> 
<dd>The number of days in the current month. Present in monthly calendar types only.</dd> 
<dt><b>firstwkday <i>n</i></b></dt> 
<dd>The weekday of the first day of the month (0 = Sunday, 1 = Monday, 6 = Saturday). Present in monthly calendar types only.</dd> 
<dt><b>mondayfirst <i>n</i></b></dt> 
<dd>An indicator of whether or not the calendar week should start with Sunday (n=0) or Monday (n=1). Present in monthly calendar types only.</dd> 
<dt><b>daynames [<i>days</i>]</b></dt> 
<dd>A seven-element array of day names; each element is a string representing the names of the days from Sunday through Saturday. Present in monthly calendar types only.</dd> 
<dt><b>prevmonthname <i>name</i></b></dt> 
<dd>The name of the previous month. Present in monthly calendar types only.</dd> 
<dt><b>daysinprevmonth <i>n</i></b></dt> 
<dd>The number of days in the previous month. Present in monthly calendar types only.</dd> 
<dt><b>prevmonthyear <i>yyyy</i></b></dt> 
<dd>The year of the previous month. (The same as <b>year</b> unless the current month is January.) Present in monthly calendar types only.</dd> 
<dt><b>nextmonthname <i>name</i></b></dt> 
<dd>The name of the following month. Present in monthly calendar types only.</dd> 
<dt><b>daysinnextmonth <i>n</i></b></dt> 
<dd>The number of days in the following month. Present in monthly calendar types only.</dd> 
<dt><b>nextmonthyear <i>yyyy</i></b></dt> 
<dd>The year of the following month. (The same as <b>year</b> unless the current month is December.) Present in monthly calendar types only.</dd> 
<dt><b>translations {<i>object</i>}</b></dt> 
<dd>A complete dump of the Remind translation table. In output for multiple months or weeks, the translation table is included only with the first month or week. Present in both weekly and monthly calendar types.</dd> 
<dt><b>entries [<i>array</i>]</b></dt> 
<dd>The <b>entries</b> key, present in both weekly and monthly calendar types, consists of an array of calendar entries; each entry is a JSON object that has the same format as described in the <b>CALENDAR</b> <b>ENTRIES</b> section in the <b>-PP FORMAT</b> section, <i>with the</i> <i>following difference</i>: In <b>-PP</b> mode, if a reminder has <b>%&quot;</b> markers, only the text between the markers is included in the <b>body</b> element. In <b>-PPP</b> mode, the entire text <i>including</i> the <b>%&quot;</b> markers is included and it's up to the back-end to extract the portion between the markers if that is desired.</dd> 
<dt><b>dates [<i>array</i>]</b></dt> 
<dd>The <b>dates</b> key, present in weekly calendar types only, contains seven entries; one for each column in the weekly calendar. Each entry is a JSON object containing the following key/value pairs:</dd>
</dl> <dl> 
<dt><b>date <i>YYYY-MM-DD</i></b></dt> 
<dd>The date of the column.</dd> 
<dt><b>day <i>DD</i></b></dt> 
<dd>The day number of the column.</dd> 
<dt><b>dayname <i>weekday_name</i></b></dt> 
<dd>The name of the weekday (possibly localized).</dd> 
<dt><b>month <i>month_name</i></b></dt> 
<dd>The name of the month (possibly localized).</dd> 
<dt><b>year <i>YYYY</i></b></dt> 
<dd>The year.</dd>
</dl>  <h2>AUTHOR</h2>
<p>rem2ps was written by Dianne Skoll &lt;dianne@skoll.ca&gt;</p> <h2>BUGS</h2>
<p>All <b>rem2ps</b> options are case-sensitive, unlike <b>Remind</b>. Any time you supply a font name or size, line thickness, or border width, it is treated as a string and sent straight to the PostScript interpreter. Thus, if you supply invalid fonts or sizes, <b>rem2ps</b> will not complain, but the resulting PostScript output will probably not work.</p>
<p>You should ensure that the values you supply for margin widths are sensible. If they are too big for the media size, <b>rem2ps</b> will not complain, but again, the PostScript output will probably not work.</p> <h2>HOME PAGE</h2>
<p>https://dianne.skoll.ca/projects/remind/</p> <h2>SEE ALSO</h2>
<p><b>remind</b>, <b>rem2pdf</b>, <b>rem2html</b>, <b>tkremind</b>.</p>
