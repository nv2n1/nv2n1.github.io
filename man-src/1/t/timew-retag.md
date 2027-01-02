---
title: "timew-retag(1)"
name: "timew-retag"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-retag/"
description: "timew-retag – replace all tags in intervals"
---

<p>timew-retag – replace all tags in intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew retag [&lt;id&gt;...] &lt;tag&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The 'retag' command is used to replace all tags in an interval with the newly provided tags. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to retag.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to retag:</p>
 <pre>$ timew retag @2 'New Tag'</pre> <p>Note that you can retag multiple intervals, with multiple tags:</p>
 <pre>$ timew retag @2 @10 @23 'Tag One' tag2 tag3</pre> <p>If there is active time tracking, you can omit the ID when you want to retag the current open interval:</p>
 <pre>$ timew start foo
$ timew retag bar</pre> <p>This results in the current interval having only the 'bar' tag.</p> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1), <b>timew-untag</b>(1)</p>
