---
title: "pastel-mix(1)"
name: "pastel-mix"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-mix/"
description: "pastel-mix – Mix two colors in the given colorspace"
---

<p>pastel-mix – Mix two colors in the given colorspace</p> <h2>SYNOPSIS</h2>
<pre><code>pastel mix [-s|--colorspace] [-f|--fraction] [-h|--help] &lt;color&gt; [color]</code></pre><h2>DESCRIPTION</h2>
<p>Create new colors by interpolating between two colors in the given colorspace.</p>
<p>Example: <br/> pastel mix --colorspace=RGB red blue</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--colorspace</b> <i>&lt;name&gt;</i> [default: Lab]</dt> 
<dd>The colorspace in which to interpolate <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>Lab</li> <li>LCh</li> <li>RGB</li> <li>HSL</li> <li>OkLab</li>
</ul> <dl> 
<dt><b>-f</b>, <b>--fraction</b> [default: 0.5]</dt> 
<dd>The number between 0.0 and 1.0 determining how much to mix in from the base color.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>color</i>&gt;</dt> 
<dd>The base color which will be mixed with the other colors</dd> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
