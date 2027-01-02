---
title: "pastel-colorblind(1)"
name: "pastel-colorblind"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-colorblind/"
description: "pastel-colorblind – Simulate a color under a certain colorblindness profile"
---

<p>pastel-colorblind – Simulate a color under a certain colorblindness profile</p> <h2>SYNOPSIS</h2>
<pre><code>pastel colorblind [-h|--help] &lt;type&gt; [color]</code></pre><h2>DESCRIPTION</h2>
<p>Convert the given color to how it would look to a person with protanopia, deuteranopia, or tritanopia</p>
<p>Example: <br/> pastel distinct 3 | pastel colorblind deuter</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>type</i>&gt;</dt> 
<dd>The type of colorblindness that should be simulated (protanopia, deuteranopia, tritanopia) <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>prot</li> <li>deuter</li> <li>trit</li>
</ul> <dl> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
