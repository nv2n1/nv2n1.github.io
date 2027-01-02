---
title: "rem2html(1)"
name: "rem2html"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rem2html/"
description: "rem2html – Convert the output of \"remind -pp\" or \"remind -ppp\" to HTML"
---

<p>rem2html – Convert the output of &quot;remind -pp&quot; or &quot;remind -ppp&quot; to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    remind -ppp [remind_options] file | rem2html [options]
    remind -pp [remind_options] file | rem2html [options]</code></pre><p>You can also use the old interchange format as below, but the -pp or -ppp versions are preferred.</p><pre><code>    remind -p [remind_options] file | rem2html [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--help, -h</dt> 
<dd>Print usage information</dd> 
<dt>--version</dt> 
<dd>Print version</dd> 
<dt>--utf8</dt> 
<dd>Assume standard input is encoded in UTF-8; write UTF-8 data to standard output.</dd> 
<dt>--backurl <i>url</i></dt> 
<dd>When producing the small calendar for the previous month, make the month name a link to <i>url</i>.</dd> 
<dt>--forwurl <i>url</i></dt> 
<dd>When producing the small calendar for the next month, make the month name a link to <i>url</i>.</dd> 
<dt>--imgbase <i>url</i></dt> 
<dd>When creating URLs for the stylesheet or external images, use <i>url</i> as the base URL.</dd> 
<dt>--pngs</dt> 
<dd>Normally, rem2html uses inline &quot;data:&quot; URLs for the moon phase images, yielding a standalone HTML file. The &quot;--pngs&quot; option makes it use external images named firstquarter.png, fullmoon.png, lastquarter.png and newmoon.png, which are expected to live in &quot;--imgbase&quot;.</dd> 
<dt>--stylesheet <i>url.css</i></dt> 
<dd>Use <i>url.css</i> as the stylesheet. If this option is used, <i>url.css</i> is interpreted relative to <b>imgbase</b> <i>unless</i> it starts with a &quot;/&quot;.</dd> 
<dt>--nostyle</dt> 
<dd>Produce basic HTML that does not use a CSS stylesheet.</dd> 
<dt>--tableonly</dt> 
<dd>Output results as a &lt;table&gt; ... &lt;/table&gt; sequence only without any &lt;html&gt; or &lt;body&gt; tags.</dd> 
<dt>--title <i>title</i></dt> 
<dd>Use <i>title</i> as the content between &lt;title&gt; and &lt;/title&gt; tags.</dd> 
<dt>--yaag</dt> 
<dd>Instead of making 7-column tables for each month, show each month as a <i>single</i> table row of 38 columns. This is the so-called &quot;year-at-a-glance&quot; format. You must use the &quot;-ppp&quot; option to &quot;remind&quot; or the --yaag option will be ignored. And this format works best if you create a calendar for an entire year (so, starting in January and using &quot;-ppp12&quot; to get 12 months' worth of reminders.)</dd> 
<dt>--prologue <i>html_text</i></dt> 
<dd>Insert <i>html_text</i> right after the &lt;body&gt; tag.</dd> 
<dt>--epilogue <i>html_text</i></dt> 
<dd>Insert <i>html_text</i> right before the &lt;/body&gt; tag.</dd>
</dl> <h2>SPECIALS SUPPORTED</h2>
<p>The rem2html back-end supports the following SPECIAL reminders:</p>
<dl> 
<dt>HTML</dt> 
<dd>Add an HTML reminder to the calendar. All HTML tags are available.</dd> 
<dt>HTMLCLASS</dt> 
<dd>Add a CSS class to the box representing the trigger date. See &quot;HIGHLIGHTING TODAY&quot; for an example</dd> 
<dt>WEEK, MOON, SHADE, COLOR</dt> 
<dd>The standard SPECIALs supported by all back-ends</dd>
</dl> <h2>INFO STRINGS SUPPORTED</h2>
<p>Rem2html supports one INFO string, namely &quot;Url&quot;. Its value should be a URL. If the &quot;Url&quot; INFO string is supplied for a normal reminder, a COLOR special, a MOON special or a WEEK special, the corresponding output is turned into a hyperlink.</p> <h2>HIGHLIGHTING TODAY</h2>
<p>Older versions of rem2html used to highlight today's date with a red outline. The current version does not do that by default. If you wish to highlight today's date, add the following reminder to your reminders file:</p>

<pre>    REM [realtoday()] SPECIAL HTMLCLASS rem-today
</pre> <h2>AUTHOR</h2>
<p>rem2html was written by Dianne Skoll with much inspiration from an earlier version by Don Schwarz.</p> <h2>HOME PAGE</h2>
<p>&lt;https://dianne.skoll.ca/projects/remind/&gt;</p> <h2>SEE ALSO</h2>
<p><b>remind</b>, <b>rem2ps</b>, <b>rem2pdf</b>, <b>tkremind</b></p>
