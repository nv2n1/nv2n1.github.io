---
title: "timew-join(1)"
name: "timew-join"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-join/"
description: "timew-join – join intervals"
---

<p>timew-join – join intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew join &lt;id&gt; &lt;id&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Joins two intervals, by using the earlier one of the two start times, and the later one of the two end times, and the combined set of tags. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the correct IDs, you can identify an intervals to join.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@1' and '@2' as the intervals you wish to join:</p>
 <pre>$ timew join @1 @2</pre> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-resize</b>(1), <b>timew-shorten</b>(1), <b>timew-split</b>(1)</p>
