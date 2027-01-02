---
title: "Swatchdog::Threshold(3)"
name: "swatchdog-threshold"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swatchdog-threshold/"
description: "Swatchdog::Threshold"
---

<pre>  Swatchdog::Threshold - Perl extension for thresholding in swatchdog(1)
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Swatchdog::Threshold;
  &amp;Swatchdog::threshold(        SWID =&gt; &lt;int&gt;,
                        TYPE =&gt; &lt;limit|threshold|both&gt;,
                        TRACK_BY =&gt; &lt;key&gt;, # like an IP addr
                        COUNT =&gt; &lt;int&gt;,
                        SECONDS =&gt; &lt;int&gt;
                        );</code></pre><h2>SWATCH SYNTAX</h2>
<pre>  threshold track_by=&lt;key&gt;,
     type=&lt;limit|threshold|both&gt;,
     count=&lt;int&gt;,
     seconds=&lt;int&gt;
</pre> <h2>DESCRIPTION</h2>
<pre>  SWID is swatchdog's internal ID number for the watchfor block
  TYPE can be limit, threshold, or both
        Limit - Alert on the 1st COUNT events during the time interval,
           then ignore events for the rest of the time interval. 
        Threshold - Alert every COUNT times we see this event during the 
           time interval.
        Both
           Alert once per time interval after seeing COUNT occurrences of the
           event, then ignore any additional events during the time interval.
  SECONDS is the time interval
</pre> <h2>AUTHOR</h2>
<p>E. Todd Atkins, todd.atkins@stanfordalumni.org</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>swatchdog</b>(1).</p>
