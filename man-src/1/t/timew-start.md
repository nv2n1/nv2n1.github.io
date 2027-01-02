---
title: "timew-start(1)"
name: "timew-start"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-start/"
description: "timew-start – start time tracking"
---

<p>timew-start – start time tracking</p> <h2>SYNOPSIS</h2>
<pre><code>timew start [&lt;date&gt;] [&lt;tag&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Begins tracking using the current time with any specified set of tags. If a tag contains multiple words, therefore containing spaces, use quotes to surround the whole tag.</p> <h2>HINTS</h2>
<p>The start command accepts the following hints:</p>
<p><b>:fill</b></p>
<p>The ':fill' hint can be used to create a new interval that starts right after the last closed interval. This is useful when you want to start tracking time immediately after finishing a previous task without specifying a start time.</p> <h2>EXAMPLES</h2>
<p>For example, this command specifies two tags ('weekend' and 'Home &amp; Garden'), the second of which requires quotes.</p>
 <pre>$ timew start weekend 'Home &amp; Garden'</pre> <p>An optional date may be specified to indicate the intended start of the tracked time:</p>
 <pre>$ timew start 8am weekend 'Home &amp; Garden'</pre> <p>If there is a previous open interval, it will be closed at the given start time.</p>
<p>Quotes are harmless if used unnecessarily.</p> <h2>SEE ALSO</h2>
<p><b>timew-cancel</b>(1), <b>timew-continue</b>(1), <b>timew-stop</b>(1), <b>timew-track</b>(1)</p>
