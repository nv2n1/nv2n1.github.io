---
title: "pastel-rotate(1)"
name: "pastel-rotate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-rotate/"
description: "pastel-rotate – Rotate the hue channel by the specified angle"
---

<p>pastel-rotate – Rotate the hue channel by the specified angle</p> <h2>SYNOPSIS</h2>
<pre><code>pastel rotate [-h|--help] &lt;degrees&gt; [color]</code></pre><h2>DESCRIPTION</h2>
<p>Rotate the HSL hue channel of a color by the specified angle (in degrees). A rotation by 180° returns the complementary color. A rotation by 360° returns to the original color.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>degrees</i>&gt;</dt> 
<dd>angle by which to rotate (in degrees, can be negative)</dd> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
