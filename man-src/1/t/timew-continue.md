---
title: "timew-continue(1)"
name: "timew-continue"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-continue/"
description: "timew-continue – resume tracking of existing interval"
---

<p>timew-continue – resume tracking of existing interval</p> <h2>SYNOPSIS</h2>
<pre><code>timew continue [&lt;id&gt;|&lt;tag&gt;...] [&lt;datetime&gt;|&lt;range&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The 'continue' command is used to resume tracking specified by a closed interval. This command is a convenient way to resume work without re-entering the tags.</p>
<p>The interval to be resumed can be specified either by its id or by a set of tags. Specifying multiple ids or both ids and tags will result in an error.</p>
<p>When given a set of tags, the first interval matching it will be taken as a blueprint for the new interval. When given neither id nor tags, the first interval in the database is taken.</p>
<p>When no datetime or range given, the new interval is started at the current time.</p> <h2>EXAMPLES</h2>
<p>Using the 'summary' command and specifying the ':ids' hint shows interval IDs. Consider the following intervals:</p>
 <pre>$ src/timew summary :ids</pre>  <pre>Wk  Date       Day ID Tags             Start      End    Time   Total
W23 2020-06-04 Thu @4 BAR           13:00:00 14:00:00 1:00:00
                   @3 BAR, FOO      14:00:00 15:00:00 1:00:00
                   @2 BAR, BAZ, FOO 15:00:00 16:00:00 1:00:00
                   @1 FOO           16:00:00 17:00:00 1:00:00 4:00:00</pre>  <pre>4:00:00</pre> <p>Simple continue</p>  <pre>$ timew continue</pre> <p>The 'continue' command creates a new open interval, starting now, with tag 'FOO'</p>
<p>Continue an interval via id</p>  <pre>$ timew continue @3</pre> <p>The 'continue' command creates a new open interval, starting now, with tags 'BAR' and 'FOO'.</p>
<p>Continue an interval via tag set</p>  <pre>$ timew continue FOO BAR</pre> <p>The 'continue' command creates a new open interval, starting now, with tags 'FOO', 'BAR', and 'BAZ'.</p>
<p>Note that the first matching interval (here '@2') is taken as a blueprint for the new interval, although '@3' would have been a perfect match for the given tag set. The command 'timew continue BAR' would have the same effect. This means that there is no way to continue '@4' via a tag set.</p>
<p>Continue an interval at a specific date &amp; time</p>  <pre>$ timew continue @4 19:00  (1)
$ timew continue FOO 19:00 (2)</pre> <p>The 'continue' command creates a new open interval</p>

<p>1.with tag 'BAR' (as specified by '@4') and start time '19:00'.</p>

<p>2.with tag 'FOO' (as specified by '@1') and start time '19:00'.</p><p>Continue an interval with a specific range</p>  <pre>$ timew continue @4 19:00 - 20:00  (1)
$ timew continue FOO 19:00 - 20:00 (2)</pre> <p>The 'continue' command creates a new closed interval</p>

<p>1.with tag 'BAR' (as specified by '@4'), start time '19:00', and end time '20:00'.</p>

<p>2.with tag 'FOO' (as specified by '@1') and start time '19:00', and end time '20:00'.</p> <h2>SEE ALSO</h2>
<p><b>timew-cancel</b>(1), <b>timew-start</b>(1), <b>timew-stop</b>(1), <b>timew-track</b>(1)</p>
