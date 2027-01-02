---
title: "timew-split(1)"
name: "timew-split"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-split/"
description: "timew-split – split intervals"
---

<p>timew-split – split intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew split &lt;id&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Ѕplits an interval into two equally sized adjacent intervals, having the same tags. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to split.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to split:</p>
 <pre>$ timew split @2</pre> <h2>SEE ALSO</h2>
<p><b>timew-join</b>(1), <b>timew-lengthen</b>(1), <b>timew-shorten</b>(1)</p>
