---
title: "timew-shorten(1)"
name: "timew-shorten"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-shorten/"
description: "timew-shorten – shorten intervals"
---

<p>timew-shorten – shorten intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew shorten &lt;id&gt;... &lt;duration&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'shorten' command is used to advance the end date of a closed interval. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to shorten.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to shorten:</p>
 <pre>$ timew shorten @2 10mins</pre> <p>Note that you can shorten multiple intervals,:</p>
 <pre>$ timew shorten @2 @10 @23 1hour</pre> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-modify</b>(1), <b>timew-resize</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1), <b>timew-untag</b>(1)</p>
