---
title: "timew-delete(1)"
name: "timew-delete"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-delete/"
description: "timew-delete – delete intervals"
---

<p>timew-delete – delete intervals</p> <h2>SYNOPSIS</h2>
<pre><code>timew delete &lt;id&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Deletes an interval. Using the 'summary' command, and specifying the ':ids' hint shows interval IDs. Using the right ID, you can identify an interval to delete.</p> <h2>EXAMPLES</h2>
<p>For example, show the IDs:</p>
 <pre>$ timew summary :week :ids</pre> <p>Then having selected '@2' as the interval you wish to delete:</p>
 <pre>$ timew delete @2</pre> <h2>SEE ALSO</h2>
<p><b>timew-cancel</b>(1)</p>
