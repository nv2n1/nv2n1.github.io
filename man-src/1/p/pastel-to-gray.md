---
title: "pastel-to-gray(1)"
name: "pastel-to-gray"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-to-gray/"
description: "pastel-to-gray – Completely desaturate a color (preserving luminance)"
---

<p>pastel-to-gray – Completely desaturate a color (preserving luminance)</p> <h2>SYNOPSIS</h2>
<pre><code>pastel to-gray [-h|--help] [color]</code></pre><h2>DESCRIPTION</h2>
<p>Completely desaturate the given color while preserving the luminance.</p>
<p>For a definition of 'luminance', see:</p>
<p> <br/> https://www.w3.org/TR/2008/REC-WCAG20-20081211/#relativeluminancedef</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
