---
title: "timew-get(1)"
name: "timew-get"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-get/"
description: "timew-get – display DOM values"
---

<p>timew-get – display DOM values</p> <h2>SYNOPSIS</h2>
<pre><code>timew get &lt;DOM&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Validates the DOM reference, then obtains the value and displays it.</p>
<p>In case of an invalid reference an error message is displayed on stderr and the exit code is 1.</p>
<p>All DOM references start with dom, there are 4 subreferences that can be accessed:</p>

<p>•dom.tracked, all intervals</p>

<p>•dom.active, active time tracking</p>

<p>•dom.tags, all tags</p>

<p>•dom.rc, configuration settings</p>
<p>See <b>timew-config</b>(7) for more details on those. It is an error to reference an interval or tag that does not exist.</p>
<p>If more than one valid DOM reference is given, the results are concatenated by a space.</p> <h2>EXAMPLES</h2>
<p>Query current time tracking</p>
<p>$ timew get dom.active 1</p><p>This query returns 1 if time tracking is active, 0 if not.</p> <p>Display the 3rd interval of a query as JSON</p>
<p>For the dom.tracked reference filtering by range and tags can be applied:</p> <pre>$ timew get dom.tracked.3.json :month FOO
{&quot;id&quot;:42,&quot;start&quot;:&quot;20250802T101224Z&quot;,&quot;end&quot;:&quot;20250802T101224Z&quot;,&quot;tags&quot;:[&quot;FOO&quot;,&quot;BAR&quot;]}</pre> <p>Note that the 3 in the reference refers to the 3rd interval in the query result, not the interval with ID 3!</p> <h2>SEE ALSO</h2>
<p><b>timew-dom</b>(7)</p>
