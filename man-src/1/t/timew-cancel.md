---
title: "timew-cancel(1)"
name: "timew-cancel"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-cancel/"
description: "timew-cancel – cancel time tracking"
---

<p>timew-cancel – cancel time tracking</p> <h2>SYNOPSIS</h2>
<pre><code>timew cancel</code></pre><h2>DESCRIPTION</h2>
<p>If there is an open interval, it is abandoned.</p> <h2>EXAMPLES</h2>
<p><b>Cancel with active time tracking</b></p>  <pre>$ timew start
...
$ timew cancel
Canceled active time tracking.</pre> <p>This deletes the open interval.</p>
<p><b>Cancel with no active time tracking</b></p>  <pre>...
$ timew stop
$ timew cancel
There is no active time tracking.</pre> <p>Cancel has no effect, only a warning is printed.</p> <h2>SEE ALSO</h2>
<p><b>timew-continue</b>(1), <b>timew-start</b>(1), <b>timew-stop</b>(1), <b>timew-track</b>(1)</p>
