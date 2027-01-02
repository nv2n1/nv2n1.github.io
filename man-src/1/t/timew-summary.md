---
title: "timew-summary(1)"
name: "timew-summary"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-summary/"
description: "timew-summary – display a time-tracking summary"
---

<p>timew-summary – display a time-tracking summary</p> <h2>SYNOPSIS</h2>
<pre><code>timew summary [&lt;range&gt;] [&lt;tag&gt;...]
timew summary [&lt;id&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Displays a table summarizing tracked time, by default for the current day. Accepts date ranges (or range hints) and tags, or IDs for filtering.</p>
<p>When IDs are given, date ranges are ignored. Specifying both, tags and IDs, is an error.</p> <h2>HINTS</h2>
<p>Apart from range hints (see <b>timew-hints</b>(7)), the summary report adheres to the following hints:</p>
<p><b>:annotations</b>, <b>:no-annotations</b></p>
<p>Toggle the display of annotations in the summary report. Can be used on the command line to override the configured setting. The ':annotations' hint adds an 'Annotation' column to the summary table. The annotation column is limited to 15 characters. Longer values in this column are truncated to 12 characters and shown with an ellipsis attached.</p>
<p><b>:holidays</b>, <b>:no-holidays</b></p>
<p>Toggle the display of holidays in the summary report. Can be used on the command line to override the configured setting.</p>
<p><b>:ids</b>, <b>:no-ids</b></p>
<p>Toggle the display of IDs in the summary report. Can be used on the command line to override the configured setting. The ':ids' hint adds an 'ID' column to the summary table. Those ids can be used for interval modification.</p>
<p><b>:tags</b>, <b>:no-tags</b></p>
<p>Toggle the display of tags in the summary report. Can be used on the command line to override the configured setting. The ':tags' hint adds a 'Tags' column to the summary table.</p> <h2>CONFIGURATION</h2>
<p><b>reports.summary.annotations</b></p>
<p>Determines whether the annotation column is shown in the summary. Can be overridden by the ':annotations' or ':no-annotations' hint, respectively. Default value is 'no'</p>
<p><b>reports.summary.holidays</b></p>
<p>Determines whether relevant holidays are shown beneath the report. Can be overridden by the ':holidays' or ':no-holidays' hint, respectively. Default value is 'yes'.</p>
<p><b>reports.summary.ids</b></p>
<p>Determines whether the id column is shown in the summary. Can be overridden by the ':ids' or ':no-ids' hint, respectively. Default value is 'no'.</p>
<p><b>reports.summary.tags</b></p>
<p>Determines whether the tags column is shown in the summary. Can be overridden by the ':tags' or ':no-tags' hint, respectively. Default value is 'yes'.</p>
<p><b>reports.summary.range</b></p>
<p>Set the date range for the summary report. The value has to correspond to a range hint, see <b>timew-hints</b>(7). Default value is 'day'</p>
<p><b>reports.summary.weekdays</b></p>
<p>Determines whether the weekday column is shown in the summary. Default value is 'yes'</p>
<p><b>reports.summary.weeks</b></p>
<p>Determines whether the week column is shown in the summary. Default value is 'yes'</p>
<p><b>tags.</b><i>&lt;tag&gt;</i><b>.color</b></p>
<p>Assigns a specific foreground and background color to a tag. Examples of valid colors include 'white', 'gray8', 'black on yellow', and 'rgb345'.</p> <h2>SEE ALSO</h2>
<p><b>timew-day</b>(1), <b>timew-hints</b>(7), <b>timew-lengthen</b>(1), <b>timew-modify</b>(1), <b>timew-month</b>(1), <b>timew-shorten</b>(1), <b>timew-tag</b>(1), <b>timew-untag</b>(1), <b>timew-week</b>(1)</p>
