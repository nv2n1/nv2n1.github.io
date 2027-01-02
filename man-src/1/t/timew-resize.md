---
title: "timew-resize(1)"
name: "timew-resize"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-resize/"
description: "timew-resize – set interval duration"
---

<p>timew-resize – set interval duration</p> <h2>SYNOPSIS</h2>
<pre><code>timew resize &lt;id&gt;... &lt;duration&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'resize' command is used to change the duration of a closed interval. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to resize.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@3' as the interval you wish to resize:</p>
 <pre>$ timew resize @3 15mins</pre> <p>Note that you can resize multiple intervals,:</p>
 <pre>$ timew resize @3 @1 @13 1hour</pre> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-modify</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1), <b>timew-untag</b>(1)</p>
