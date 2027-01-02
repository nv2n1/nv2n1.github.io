---
title: "pastel-distinct(1)"
name: "pastel-distinct"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-distinct/"
description: "pastel-distinct – Generate a set of visually distinct colors"
---

<p>pastel-distinct – Generate a set of visually distinct colors</p> <h2>SYNOPSIS</h2>
<pre><code>pastel distinct [-m|--metric] [-v|--verbose] [-h|--help] [count] [color]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a set of visually distinct colors by maximizing the perceived color difference between pairs of colors.</p>
<p>The default parameters for the optimization procedure (simulated annealing) should work fine for up to 10-20 colors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--metric</b> <i>&lt;name&gt;</i> [default: CIE76]</dt> 
<dd>Distance metric to compute mutual color distances. The CIEDE2000 is more accurate, but also much slower. <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>CIEDE2000</li> <li>CIE76</li>
</ul> <dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print simulation output to STDERR</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>count</i>] [default: 10]</dt> 
<dd>Number of distinct colors in the set</dd> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
