---
title: "pastel-gradient(1)"
name: "pastel-gradient"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-gradient/"
description: "pastel-gradient – Generate an interpolating sequence of colors"
---

<p>pastel-gradient – Generate an interpolating sequence of colors</p> <h2>SYNOPSIS</h2>
<pre><code>pastel gradient [-n|--number] [-s|--colorspace] [-h|--help] &lt;color&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Generate a sequence of colors that interpolates between the specified colors. The interpolation is performed in the specified color space.</p>
<p>Example: <br/> pastel gradient --colorspace=HSL ffffcc fd8d3c <br/> pastel gradient 555ee4 white d84341 -n 15</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--number</b> <i>&lt;count&gt;</i> [default: 10]</dt> 
<dd>Number of colors to generate</dd> 
<dt><b>-s</b>, <b>--colorspace</b> <i>&lt;name&gt;</i> [default: Lab]</dt> 
<dd>The colorspace in which to interpolate <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>Lab</li> <li>LCh</li> <li>RGB</li> <li>HSL</li> <li>OkLab</li>
</ul> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>color</i>&gt;</dt> 
<dd>Color stops in the color gradient</dd>
</dl>
