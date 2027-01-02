---
title: "pastel-random(1)"
name: "pastel-random"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-random/"
description: "pastel-random – Generate a list of random colors"
---

<p>pastel-random – Generate a list of random colors</p> <h2>SYNOPSIS</h2>
<pre><code>pastel random [-s|--strategy] [-n|--number] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a list of random colors.</p>
<p>Example: <br/> pastel random -n 20 --strategy lch_hue</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--strategy</b></dt> 
<dd>Randomization strategy: <br/> vivid: random hue, limited saturation and lightness values <br/> rgb: samples uniformly in RGB space <br/> gray: random gray tone (uniform) <br/> lch_hue: random hue, fixed lightness and chroma <p>Default strategy: 'vivid'</p>  </dd> 
<dt><b>-n</b>, <b>--number</b> <i>&lt;count&gt;</i> [default: 10]</dt> 
<dd>Number of colors to generate</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
