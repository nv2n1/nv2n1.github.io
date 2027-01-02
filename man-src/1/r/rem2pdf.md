---
title: "rem2pdf(1)"
name: "rem2pdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rem2pdf/"
description: "rem2pdf – draw a PDF, SVG or PostScript calendar from Remind output"
---

<p>rem2pdf – draw a PDF, SVG or PostScript calendar from Remind output</p> <h2>SYNOPSIS</h2>
<pre><code>    remind -pp [remind_options] file | rem2pdf [options] &gt; output.pdf
    remind -pp [remind_options] file | rem2pdf --svg [options] &gt; output.svg
    remind -pp [remind_options] file | rem2pdf --ps [options] &gt; output.ps
    remind -pp [remind_options] file | rem2pdf --eps [options] &gt; output.eps</code></pre><h2>DESCRIPTION</h2>
<p><b>rem2pdf</b> reads the standard input, which should be the results of running <b>remind</b> with the <b>-p</b>, <b>-pp</b> or <b>-ppp</b> options. It emits PDF, SVG or PostScript code that draws a calendar to standard output. (The addition of support for SVG and PostScript means that rem2pdf is increasingly misnamed...)</p>
<p><b>rem2pdf</b> uses the Pango text formatting library (&lt;https://pango.gnome.org/&gt;) and the Cairo graphics library (&lt;https://www.cairographics.org/&gt;) to produce its output. The CPAN modules Pango (&lt;https://metacpan.org/pod/Pango&gt;) and Cairo (&lt;https://metacpan.org/pod/Cairo&gt;) are prerequisites.</p>
<p><b>rem2pdf</b> assumes that its input stream is valid UTF-8. If this is not the case, it may render output incorrectly or even fail to render output at all.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--ps</dt> 
<dd>Output PostScript instead of PDF.</dd> 
<dt>--eps</dt> 
<dd>Output Encapsulated PostScript instead of PDF. In this case, you should feed &quot;rem2pdf&quot; only one month's worth of calendar data, because it cannot create a multi-page encapsulated PostScript file.</dd> 
<dt>--svg</dt> 
<dd>Output SVG instead of PDF. In this case, you should feed &quot;rem2pdf&quot; only one month's worth of calendar data, because it cannot create a multi-page SVG file.</dd> 
<dt>--landscape, -l</dt> 
<dd>Print the calendar in landscape orientation. Essentially, this swaps the width and height of the output media.</dd> 
<dt>--small-calendars=<i>n</i>, -c<i>n</i></dt> 
<dd>Control the inclusion of small calendars for the previous and next month. Possible values for <i>n</i> are:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Do not draw any small calendars</dd> 
<dt>1</dt> 
<dd>Place the small calendars at the bottom-right if there is room; otherwise, place them at the top-left.</dd> 
<dt>2</dt> 
<dd>Place the small calendars at the top-left if there is room; otherwise, place them at the bottom-right.</dd> 
<dt>3</dt> 
<dd>Place the previous month's small calendar at the top-left and the next month's at the bottom-right if there is room; otherwise, follow <i>n</i>=1. A moment's thought reveals that an option which splits the calendars if there is room and otherwise follows <i>n</i>=2 yields the same results.</dd>
</dl> 
<dl> 
<dt>--left-numbers, -x</dt> 
<dd>Draw the day numbers in the top-left corner of each day's box rather than the default top-right.</dd> 
<dt>--fill-page, -e</dt> 
<dd>Make the calendar fill the available space on the page.</dd> 
<dt>--avoid-overfull</dt> 
<dd>If a calendar box is going to overflow, try to make the entries fit by decreasing the font size. Using the --avoid-overfull option automatically enables the --fill-page option.</dd> 
<dt>--media=<i>media</i>, -m<i>media</i></dt> 
<dd>Specify the paper size (Letter, A4, etc.) For a list of valid media sizes, run:  <pre>    rem2pdf --media=help
    </pre> <p>The default media size will be marked with an asterisk.</p> </dd> 
<dt>--width=<i>n</i>, -w<i>n</i>, --height=<i>m</i>, -h<i>m</i></dt> 
<dd>Rather than specifying a named media size, directly specify the width and height of the output in 1/72ndths of an inch. You must specify both width and height for the options to be respected.</dd> 
<dt>--title-font=<i>font</i></dt> 
<dd>Specify the font used for the calendar title. It can be any font that the Pango library on your system can use. The default is Sans. If you choose a font with spaces in its name, you may need to quote this argument.</dd> 
<dt>--header-font=<i>font</i></dt> 
<dd>Specify the font used for the weekday names. The default is Sans.</dd> 
<dt>--daynum-font=<i>font</i></dt> 
<dd>Specify the font used for the day numbers. The default is Sans Bold Oblique.</dd> 
<dt>--entry-font=<i>font</i></dt> 
<dd>Specify the font used for calendar entries. The default is Sans.</dd> 
<dt>--small-cal-font=<i>font</i></dt> 
<dd>Specify the font used for the small next- and previous-month calendars. The default is Sans.</dd> 
<dt>--title-size=<i>n</i></dt> 
<dd>Specify the size of the title font in 1/72ndths of an inch. The default is 14. This size, and indeed all following sizes, may be specified as floating-point numbers.</dd> 
<dt>--header-size=<i>n</i></dt> 
<dd>Specify the size of the header font in 1/72ndths of an inch. The default is 14.</dd> 
<dt>--daynum-size=<i>n</i></dt> 
<dd>Specify the size of the day number font in 1/72ndths of an inch. The default is 14 for monthly calendars or 10 for weekly calendars. (Weekly calendars don't have day numbers in the calendar boxes, but this setting is used to scale the size of moon phase indicators.)</dd> 
<dt>--entry-size=<i>n</i></dt> 
<dd>Specify the size of the calendar entry font in 1/72ndths of an inch. The default is 8.</dd> 
<dt>--border-size=<i>n</i></dt> 
<dd>Specify the size of the blank border between the contents of a calendar box and the centre of the lines surrounding it, in 1/72ndths of an inch. The default is 4.</dd> 
<dt>--entry-spacing=<i>n</i></dt> 
<dd>Specify the amount of extra space, in 1/72ndths of an inch, to leave between calendar entries in a given calendar box. The default is one-half of the --border-size value.</dd> 
<dt>--line-thickness=<i>n</i></dt> 
<dd>Specify the thickness of the lines drawn on the calendar. The default is 1.</dd> 
<dt>--margin-top=<i>n</i></dt> 
<dd>The size of the margin at the top of the page in 1/72ndths of an inch. The default is 36.</dd> 
<dt>--margin-bottom=<i>n</i></dt> 
<dd>The size of the margin at the bottom of the page in 1/72ndths of an inch. The default is 36.</dd> 
<dt>--margin-left=<i>n</i></dt> 
<dd>The size of the margin at the left of the page in 1/72ndths of an inch. The default is 36.</dd> 
<dt>--margin-right=<i>n</i></dt> 
<dd>The size of the margin at the right of the page in 1/72ndths of an inch. The default is 36.</dd> 
<dt>--line-color=RGB</dt> 
<dd>The color of the calendar grid lines. For this option and all following color options, the color may be specified as either 3 or 6 hex digits, specifying the R, G and B components respectively. For example, FFFFFF is white, FF0000 is a saturated red, and so on. If you supply 3 hex digits, then they are effectively doubled, so that (for example) 5AF is expanded to 55AAFF.</dd> 
<dt>--title-color=RGB</dt> 
<dd>The color of the calendar title at the top of the page.</dd> 
<dt>--header-color=RGB</dt> 
<dd>The color of the weekday names in the header row.</dd> 
<dt>--daynum-color=RGB</dt> 
<dd>The color of the day numbers (and the moon phases, if any.)</dd> 
<dt>--smallcal-color=RGB</dt> 
<dd>The color of the small monthly calendars, if any.</dd> 
<dt>--bg-color=RGB</dt> 
<dd>The color of the page background. <p>Note that all colors default to black (000) except for the page background, which defaults to no color at all (ie, transparent).</p> </dd> 
<dt>--title-url=URL</dt> 
<dd>Make the calendar title a link to URL. Note that no syntax checking is done on the URL; it's up to you to make sure it is valid.</dd> 
<dt>--wrap, -y</dt> 
<dd>Modify the calendar so that if it would normally require 6 rows to print, then the last day (or last two days, as needed) are moved to the first row of the calendar, and adjust the small calendar positions as needed. This results in a calendar that only requires 5 rows, but with the last day or two appearing in the <i>first</i> row.</dd> 
<dt>--weeks-per-page=<i>n</i>, -p<i>n</i>.</dt> 
<dd>This option is only used for weekly calendars. <i>n</i> is the number of weeks to print per page; it is an integer that can range from 1 to 4.</dd> 
<dt>--verbose, -v</dt> 
<dd>Print (on STDERR) the name of the month and year for each month that is rendered.</dd> 
<dt>--version</dt> 
<dd>Print the version of rem2pdf and exit.</dd> 
<dt>--help</dt> 
<dd>Print a brief summary of rem2pdf usage.</dd>
</dl> <h2>USAGE</h2>
<p>To use <b>rem2pdf</b>, pipe the output of <b>remind</b> with one of the <b>-p</b>, <b>-pp</b> or <b>-ppp</b> options into <b>rem2pdf</b>. The PDF output will be sent to standard output. So for example, to print a 12-month calendar for the year 2030, use:</p>

<pre>  remind -pp12 /dev/null Jan 2030 | rem2pdf -e -l -c3 | lpr
</pre>
<p>You can concatenate multiple <b>remind</b> runs. For example, the following will produce a PDF calendar for January through March of 2023, and June of 2023 (for a total of four pages);</p>

<pre>  (remind -pp3 /dev/null Jan 2023 ; \
   remind -pp /dev/null June 2023) | rem2pdf -e -l -c3 &gt; cal.pdf
</pre> <h2>FORMATTED TEXT</h2>
<p><b>rem2pdf</b> supports a <b>SPECIAL</b> reminder type called <b>PANGO</b>. This lets you format text using the Pango markup language, described at &lt;https://docs.gtk.org/Pango/pango_markup.html&gt;. Here are some examples:</p>

<pre>  REM Mon SPECIAL PANGO &lt;b&gt;Bold&lt;/b&gt; and &lt;i&gt;italic&lt;/i&gt;
  REM Tue SPECIAL PANGO &lt;span face=&quot;zapf chancery&quot;&gt;Fancy&lt;/span&gt;
  REM Wed SPECIAL PANGO &lt;span foreground=&quot;red&quot;&gt;&lt;b&gt;Bold red&lt;/b&gt;&lt;/span&gt;
</pre>
<p>Other back-ends such as <b>rem2ps</b> and <b>rem2html</b> will ignore PANGO special reminders.</p>
<p>Neither <b>remind</b> nor <b>rem2pdf</b> will check the markup to ensure it is syntactically correct. If you use invalid Pango markup, the Pango library will print a warning and <b>rem2pdf</b> will not render any output for the invalid reminder.</p> <h2>INFO STRINGS SUPPORTED</h2>
<p>rem2pdf supports one INFO string, namely &quot;Url&quot;. Its value should be a URL. If the &quot;Url&quot; INFO string is supplied for a normal reminder, a COLOR special, a MOON special, a PANGO special or a WEEK special, the corresponding output is turned into a hyperlink.</p> <h2>WEEKLY CALENDARS</h2>
<p><b>rem2pdf</b> will produce weekly calendars if you invoke <b>remind</b> with the <b>-p+</b> option. the <b>--weeks-per-page</b> option specifies how many weeks' worth of reminders to print per page, and can range from 1 to 4.</p> <h2>ABSOLUTELY-POSITIONED TEXT</h2>
<p>If your <b>PANGO</b> special reminder starts with &quot;@<i>x</i>,<i>y</i>&quot; where <i>x</i> and <i>y</i> are floating-point numbers, then the Pango marked-up text is positioned absolutely with respect to the day's box (and is not counted when calculating the box's height.)</p>
<p>A positive <i>x</i> value positions the left edge of the text <i>x</i> points to the right of the left side of the calendar box, while a negative <i>x</i> value positions the right edge of the text <i>x</i> points to the left of the right side of the calendar box.</p>
<p>A positive <i>y</i> value positions the top edge of the text <i>y</i> points below the top of the calendar box, while a negative <i>y</i> value positions the bottom edge of the text <i>y</i> points above the bottom of the calendar box. Note that the coordinates are relative to the center of the lines that delineate the boxes; you should use an <i>x</i> value whose absolute value is at least 2 and a <i>y</i> value whose absolute value is at least 4 to avoid colliding with the lines.</p>
<p>If you use absolutely-positioned text, it's up to you to make sure it doesn't overlap other text; <b>rem2pdf</b> takes no special precautions to prevent this.</p>
<p>As an example, this places Sunrise and Sunset times at the bottom left of each calendar box:</p>

<pre>  REM SPECIAL PANGO @2,-4 &lt;span size=&quot;4800&quot;&gt;&lt;i&gt;Rise [sunrise($U)] Set [sunset($U)]&lt;/i&gt;&lt;/span&gt;
</pre>
<p>(Note that Pango expresses font sizes in 1024's of a point, so a size of 4800 works out to about 4.6 points.)</p> <h2>AUTHOR</h2>
<p><b>Rem2PDF</b> was written by Dianne Skoll &lt;dianne@skoll.ca&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;https://dianne.skoll.ca/projects/remind/&gt;</p> <h2>SEE ALSO</h2>
<p><b>remind</b>, <b>rem2ps</b>, <b>rem2html</b>, <b>tkremind</b></p>
