---
title: "pastel-desaturate(1)"
name: "pastel-desaturate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-desaturate/"
description: "pastel-desaturate – Decrease color saturation by a specified amount"
---

<p>pastel-desaturate – Decrease color saturation by a specified amount</p> <h2>SYNOPSIS</h2>
<pre><code>pastel desaturate [-h|--help] &lt;amount&gt; [color]</code></pre><h2>DESCRIPTION</h2>
<p>Decrease the saturation of a color by subtracting a certain amount from the HSL saturation channel. If the amount is negative, the color will be saturated instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>amount</i>&gt;</dt> 
<dd>Amount of saturation to subtract (number between 0.0 and 1.0)</dd> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
