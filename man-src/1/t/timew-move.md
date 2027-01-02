---
title: "timew-move(1)"
name: "timew-move"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-move/"
description: "timew-move – change interval start-time"
---

<p>timew-move – change interval start-time</p> <h2>SYNOPSIS</h2>
<pre><code>timew move &lt;id&gt; &lt;date&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'move' command is used to reposition an interval at a new start time. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to move.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to move:</p>
 <pre>$ timew move @2 9am</pre> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-modify</b>(1), <b>timew-resize</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1), <b>timew-untag</b>(1)</p>
