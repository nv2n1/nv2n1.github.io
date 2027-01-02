---
title: "pastel-set(1)"
name: "pastel-set"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-set/"
description: "pastel-set – Set a color property to a specific value"
---

<p>pastel-set – Set a color property to a specific value</p> <h2>SYNOPSIS</h2>
<pre><code>pastel set [-h|--help] &lt;property&gt; &lt;value&gt; [color]</code></pre><h2>DESCRIPTION</h2>
<p>Set the given property to a specific value Example: <br/> pastel random | pastel set luminance 0.9</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>property</i>&gt;</dt> 
<dd>The property that should be changed <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>lightness</li> <li>hue</li> <li>chroma</li> <li>lab-a</li> <li>lab-b</li> <li>oklab-l</li> <li>oklab-a</li> <li>oklab-b</li> <li>red</li> <li>green</li> <li>blue</li> <li>hsl-hue</li> <li>hsl-saturation</li> <li>hsl-lightness</li> <li>alpha</li>
</ul> <dl> 
<dt>&lt;<i>value</i>&gt;</dt> 
<dd>The new numerical value of the property</dd> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
