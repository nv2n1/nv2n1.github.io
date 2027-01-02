---
title: "timew-stop(1)"
name: "timew-stop"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-stop/"
description: "timew-stop – stop time tracking"
---

<p>timew-stop – stop time tracking</p> <h2>SYNOPSIS</h2>
<pre><code>timew stop [&lt;date&gt;] [&lt;tag&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Stops tracking time. If tags are specified, then they are no longer tracked. If no tags are specified, all tracking stops.</p> <h2>EXAMPLES</h2>
<p>For example:</p>
 <pre>$ timew start tag1 tag2
...
$ timew stop tag1</pre> <p>Initially time is tracked for both 'tag1' and 'tag2', then 'tag1' tracking is stopped, leaving tag2 active. To stop all tracking:</p>
 <pre>$ timew stop</pre> <h2>SEE ALSO</h2>
<p><b>timew-cancel</b>(1), <b>timew-continue</b>(1), <b>timew-start</b>(1), <b>timew-track</b>(1)</p>
