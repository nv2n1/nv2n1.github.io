---
title: "timew-untag(1)"
name: "timew-untag"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-untag/"
description: "timew-untag – remove tags from intervals"
---

<p>timew-untag – remove tags from intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew untag [&lt;id&gt;... ] &lt;tag&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The 'untag' command is used to remove a tag from an interval. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to untag.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to untag:</p>
 <pre>$ timew untag @2 'Old Tag'</pre> <p>Note that you can untag multiple intervals, with multiple tags:</p>
 <pre>$ timew untag @2 @10 @23 'Old Tag' tag2 tag3</pre> <p>If there is active time tracking, you can omit the ID when you want to remove tags from the current open interval:</p>
 <pre>$ timew start foo bar
$ timew untag bar</pre> <p>This results in the current interval having tag 'foo' but not 'bar'.</p> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-retag</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1), <b>timew-tag</b>(1)</p>
