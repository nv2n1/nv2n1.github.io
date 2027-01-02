---
title: "timew-tag(1)"
name: "timew-tag"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-tag/"
description: "timew-tag – add tags to intervals"
---

<p>timew-tag – add tags to intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew tag [&lt;id&gt;...] &lt;tag&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The 'tag' command is used to add a tag to an interval. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to tag.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to tag:</p>
 <pre>$ timew tag @2 'New Tag'</pre> <p>Note that you can tag multiple intervals, with multiple tags:</p>
 <pre>$ timew tag @2 @10 @23 'Tag One' tag2 tag3</pre> <p>If there is active time tracking, you can omit the ID when you want to add tags to the current open interval:</p>
 <pre>$ timew start foo
$ timew tag bar</pre> <p>This results in the current interval having tags 'foo' and 'bar'.</p> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-retag</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1), <b>timew-untag</b>(1)</p>
