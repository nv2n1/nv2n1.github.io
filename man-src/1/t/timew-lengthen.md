---
title: "timew-lengthen(1)"
name: "timew-lengthen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-lengthen/"
description: "timew-lengthen – lengthen intervals"
---

<p>timew-lengthen – lengthen intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew lengthen &lt;id&gt;... &lt;duration&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'lengthen' command is used to defer the end date of a closed interval. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to lengthen.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to lengthen:</p>
 <pre>$ timew lengthen @2 10mins</pre> <p>Note that you can lengthen multiple intervals,:</p>
 <pre>$ timew lengthen @2 @10 @23 1hour</pre> <h2>SEE ALSO</h2>
<p><b>timew-modify</b>(1), <b>timew-resize</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1), <b>timew-untag</b>(1)</p>
