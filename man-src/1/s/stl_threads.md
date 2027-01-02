---
title: "stl_threads(1)"
name: "stl_threads"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_threads/"
description: "stl_threads – stl_threads outputs an STL file with male or female threads per the ISO metric screw thread standard."
---

<p>stl_threads – stl_threads outputs an STL file with male or female threads per the ISO metric screw thread standard.</p> <h2>DESCRIPTION</h2>
<p>stl_threads outputs an STL file with male or female threads per the ISO metric screw thread standard.</p>
<p>usage: stl_threads [ <b>-f</b> ] [ <b>-D</b> &lt;diameter&gt; ] [ <b>-P</b> &lt;pitch&gt; ] [ <b>-a</b> &lt;angle&gt; ]</p>
<dl> 
 
<dd>[ <b>-h</b> &lt;height&gt; ] [ <b>-s</b> &lt;segments&gt; ] &lt;output file&gt;</dd> 
 
<dd>Outputs an stl file with male or female screw threads per the ISO metric screw thread standard (http://en.wikipedia.org/wiki/ISO_metric_screw_thread).</dd>
</dl>
<p><b>-f</b> - Outputs female threads (defaults to male).</p>
<p><b>-D</b> &lt;diameter&gt; - Changes to major diameter of the threads.</p>
<p><b>-P</b> &lt;pitch&gt; - Changes the height of a single thread, aka the pitch per the</p>
<dl> 
 
<dd>ISO metric standard.</dd>
</dl>
<p><b>-h</b> &lt;height&gt; - Changes the total height of the threads.</p>
<p><b>-a</b> &lt;angle&gt; - Changes the thread angle (degrees). The standard (and default)</p>
<dl> 
 
<dd>is 60 degrees. For 3D printing this can cause overhang issues as 60 degrees results in a 30 degree angle with the ground plane. Setting to 90 degrees results in a 45 degree angle with the ground plane.</dd>
</dl>
<dl> 
<dt><b>-s</b> &lt;segments&gt; - Changes the resolution of the generated STL file. More</dt> 
<dd>segments yields finer resolution. &lt;segments&gt; is the number of segments to approximate a circle. Defaults to 72 (every 5 degrees).</dd> 
<dt><b>-o</b> &lt;outer female diameter&gt; - When generating female threads, this is the</dt> 
<dd>outer diameter. Must be greater than &lt;diameter&gt;.</dd>
</dl>
