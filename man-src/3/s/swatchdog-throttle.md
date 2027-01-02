---
title: "Swatchdog::Throttle(3)"
name: "swatchdog-throttle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swatchdog-throttle/"
description: "Swatchdog::Throttle"
---

<pre>  Swatchdog::Throttle - Perl extension for throttling and thresholding in swatchdog(1)
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Swatchdog::Throttle;
  throttle(
           extra_cuts =&gt; @array_of_regular_expressions,
           hold_dhms =&gt; @DHMS,
           key =&gt; 'log'|&lt;regex&gt;|&lt;user defined&gt;,
           log_msg =&gt; &lt;message&gt;,
           threshold =&gt; &lt;n&gt;,
           time_from =&gt; 'realtime'|'timestamp',
           time_regex =&gt; &lt;regex&gt;,
          );</code></pre><h2>SWATCH SYNTAX</h2>
<pre>  throttle threshold=&lt;n&gt;,\
           delay=&lt;hours&gt;:&lt;minutes&gt;:&lt;seconds&gt;,\
           key=log|regex|&lt;regex&gt;
</pre>  <h2>AUTHOR</h2>
<p>E. Todd Atkins, todd.atkins@stanfordalumni.org</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>swatchdog</b>(1).</p>
