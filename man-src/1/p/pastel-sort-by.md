---
title: "pastel-sort-by(1)"
name: "pastel-sort-by"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-sort-by/"
description: "pastel-sort-by – Sort colors by the given property"
---

<p>pastel-sort-by – Sort colors by the given property</p> <h2>SYNOPSIS</h2>
<pre><code>pastel sort-by [-r|--reverse] [-u|--unique] [-h|--help] [sort-order] [color]</code></pre><h2>DESCRIPTION</h2>
<p>Sort a list of colors by the given property.</p>
<p>Example: <br/> pastel random -n 20 | pastel sort-by hue | pastel format hex</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reverse the sort order</dd> 
<dt><b>-u</b>, <b>--unique</b></dt> 
<dd>Remove duplicate colors (equality is determined via RGB values)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>sort-order</i>] [default: hue]</dt> 
<dd>Sort order <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>brightness</li> <li>luminance</li> <li>hue</li> <li>chroma</li> <li>random</li>
</ul> <dl> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
