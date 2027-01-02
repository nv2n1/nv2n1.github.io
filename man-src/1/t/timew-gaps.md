---
title: "timew-gaps(1)"
name: "timew-gaps"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-gaps/"
description: "timew-gaps – display time tracking gaps"
---

<p>timew-gaps – display time tracking gaps</p> <h2>SYNOPSIS</h2>
<pre><code>timew gaps [&lt;range&gt;] [&lt;tag&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Displays a summary of time that is neither tracked nor excluded from tracking.</p>
<p>The 'reports.gaps.range' configuration setting overrides the default date range. The ':blank' hint causes only the excluded time to be shown, with no tracked time. The default date range shown is ':day'.</p> <h2>HINTS</h2>
<p>Apart from range hints (see <b>timew-hints</b>(7)), the gaps report adheres to the following hints:</p>
<p><b>:blank</b></p>
<p>Show only the time that is excluded from tracking, without showing any tracked time.</p> <h2>CONFIGURATION</h2>
<p><b>reports.gaps.range</b></p>
<p>For reports that show a range of data, this setting will override the default value. The value should be a range hint, see <b>timew-hints</b>(7).</p> <h2>SEE ALSO</h2>
<p><b>timew-summary</b>(1)</p>
