---
title: "timew-chart(1)"
name: "timew-chart"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-chart/"
description: "timew-chart – display chart report"
---

<p>timew-chart – display chart report</p> <h2>SYNOPSIS</h2>
<pre><code>timew day [&lt;range&gt;] [&lt;tag&gt;...]
timew month [&lt;range&gt;] [&lt;tag&gt;...]
timew week [&lt;range&gt;] [&lt;tag&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>A chart summarizes the tracked and untracked time with colored blocks drawn on a timeline. It accepts date ranges and tags for filtering. There are three types: <b>day</b>, <b>week</b>, and <b>month</b> with their respective commands. The <b>reports.</b><i>&lt;type&gt;</i><b>.range</b> configuration setting overrides the default date range. One can override the global default date range with the <b>reports.range</b> configuration. For more details, and precise times, use the 'summary' report.</p>
<p><b>month</b></p>
<p>The month command shows a chart depicting a single month (current month by default). The default date range shown is <b>:month</b>.</p>
<p><b>week</b></p>
<p>The week command shows a chart depicting a single week (current week by default). The default date range shown is <b>:week</b>.</p>
<p><b>day</b></p>
<p>The day command shows a chart depicting a single day (today by default). The default date range shown is <b>:day</b>.</p> <h2>HINTS</h2>
<p>Apart from range hints (see <b>timew-hints</b>(7)), the chart reports adhere to the following hints:</p>
<p><b>:blank</b></p>
<p>The ':blank' hint causes only the excluded time to be shown, with no tracked time. This can be used to display the exclusions.</p>
<p><b>:ids</b></p>
<p>The ':ids' hint causes the intervals to be displayed with their IDs</p> <h2>CONFIGURATION</h2>
<p><i>&lt;type&gt;</i> is one of <b>month</b>, <b>week</b>, <b>day</b>.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.cell</b></p>
<p>Determines how many minutes are represented by a single character cell, for the charts. The value must be greater than '0'. A value of '15' means that an hour is represented by 60/15, or 4 character cells. Suitable values are the divisors of 60 (30, 20, 15, 12, ...). Default value is '15'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.day</b></p>
<p>Determines whether the current day of the month is shown at left margin. Default value is 'yes'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.holidays</b></p>
<p>Determines whether relevant holidays are shown beneath the report. Default value is 'yes'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.hours</b></p>
<p>Determines how the &lt;type&gt; report shows all the hours in a day ('all'), or is limited to only hours when data is tracked ('auto'). Default value is 'all'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.lines</b></p>
<p>Determines how many lines are used to render each day on the &lt;type&gt; report. Default value is '1'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.month</b></p>
<p>Determines whether the current month is shown at left margin. Default value is 'yes'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.range</b></p>
<p>For reports that show a range of data, this setting will override the default value. The value has to be a range hint (without the prefix colon), see <b>timew-hints</b>(7).</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.spacing</b></p>
<p>Specifies how many spaces are inserted between the hours in the &lt;type&gt; report exclusions. A value of '0' yields a more compact report. Default value is '1'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.axis</b></p>
<p>The value 'internal' puts the hour markers (timeline at the top) inside the exclusion blocks, 'external' puts the hour markers in a separate line; additional values might be defined in the future. Default is 'internal' for the day report and 'external' for other reports.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.summary</b></p>
<p>Determines whether the hours summary is shown. Default value is 'on'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.totals</b></p>
<p>Determines whether the time totals are shown for each day on the report. Default value is 'on'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.week</b></p>
<p>Determines whether the current week number is shown at left margin. Default value is 'yes'.</p>
<p><b>reports.</b><i>&lt;type&gt;</i><b>.weekday</b></p>
<p>Determines whether the current weekday is shown at left margin. Default value is 'yes'.</p>
<p><b>tags.</b><i>&lt;tag&gt;</i><b>.color</b></p>
<p>Assigns a specific foreground and background color to a tag, instead of the default color palette determined by your current theme. Examples of valid colors include 'white', 'gray8', 'black on yellow', and 'rgb345'.</p> <h2>EXAMPLES</h2>
<p>Charts accept date ranges and/or tags, or ids for filtering:</p>
 <pre>$ timew month 1st - today
$ timew week FOO BAR
$ timew day @3 @4</pre> <p>See <b>timew-ranges</b>(7) and <b>timew-hints</b>(7) on the different ways to provide date ranges.</p> <h2>SEE ALSO</h2>
<p><b>timew-summary</b>(1)</p>
