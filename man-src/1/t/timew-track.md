---
title: "timew-track(1)"
name: "timew-track"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-track/"
description: "timew-track – add intervals to the database"
---

<p>timew-track – add intervals to the database</p> <h2>SYNOPSIS</h2>
<pre><code>timew track &lt;range&gt; [&lt;tag&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The track command is used to add tracked time in the past. Perhaps you forgot to record time, or are just filling in old entries.</p> <h2>HINTS</h2>
<p>Apart from range hints (see <b>timew-hints</b>(7)), the track command accepts the following hints:</p>
<p><b>:fill</b></p>
<p>The ':fill' hint can be used to create a new interval that fills the gap between two adjacent intervals.</p> <h2>EXAMPLES</h2>
<p><b>Recording a closed interval</b></p>
<p>For example:</p> <pre>$ timew track :yesterday 'Training Course'
$ timew track 9am - 11am 'Staff Meeting'</pre> <p>Note that the track command expects a closed interval (start and end time), when recording. If a closed interval is not provided, the 'track' command behaves the same as the 'start' command.</p> <p><b>Filling the gap between two intervals</b></p>
<p>To fill the gap between two intervals, without having to specify the exact times, one can use the :fill hint. When e.g. the first interval ends some time before 10:00 and the second interval starts some time after 11:00, calling</p> <pre>$ timew track 10:00 - 11:00 :fill 'Coffee Break'</pre> <p>will instruct Timewarrior to expand the interval such that it starts right after the first interval and ends right before the second interval.</p> <h2>SEE ALSO</h2>
<p><b>timew-cancel</b>(1), <b>timew-continue</b>(1), <b>timew-start</b>(1), <b>timew-stop</b>(1)</p>
