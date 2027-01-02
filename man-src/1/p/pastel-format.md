---
title: "pastel-format(1)"
name: "pastel-format"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-format/"
description: "pastel-format – Convert a color to the given format"
---

<p>pastel-format – Convert a color to the given format</p> <h2>SYNOPSIS</h2>
<pre><code>pastel format [-h|--help] [type] [color]</code></pre><h2>DESCRIPTION</h2>
<p>Convert the given color(s) to a specific format.</p>
<p>Example: <br/> pastel random -n 20 | pastel format rgb</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>type</i>] [default: hex]</dt> 
<dd>Output format type. Note that the 'ansi-*-escapecode' formats print ansi escape sequences to the terminal that will not be visible unless something else is printed in addition. <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>rgb</li> <li>rgb-float</li> <li>rgb-r</li> <li>rgb-g</li> <li>rgb-b</li> <li>hex</li> <li>hsl</li> <li>hsl-hue</li> <li>hsl-saturation</li> <li>hsl-lightness</li> <li>hsv</li> <li>hsv-hue</li> <li>hsv-saturation</li> <li>hsv-value</li> <li>lch</li> <li>lch-lightness</li> <li>lch-chroma</li> <li>lch-hue</li> <li>oklch</li> <li>oklch-lightness</li> <li>oklch-chroma</li> <li>oklch-hue</li> <li>lab</li> <li>lab-a</li> <li>lab-b</li> <li>oklab</li> <li>oklab-l</li> <li>oklab-a</li> <li>oklab-b</li> <li>luminance</li> <li>brightness</li> <li>ansi-8bit</li> <li>ansi-24bit</li> <li>ansi-8bit-value</li> <li>ansi-8bit-escapecode</li> <li>ansi-24bit-escapecode</li> <li>cmyk</li> <li>name</li>
</ul> <dl> 
<dt>[<i>color</i>]</dt> 
<dd>Colors can be specified in many different formats, such as #RRGGBB, RRGGBB, #RGB, 'rgb(…, …, …)', 'hsl(…, …, …)', 'gray(…)' or simply by the name of the color. The identifier '-' can be used to read a single color from standard input. Also, the special identifier 'pick' can be used to run an external color picker to choose a color. If no color argument is specified, colors will be read from standard input. Examples (all of these specify the same color): <br/> - lightslategray <br/> - '#778899' <br/> - 778899 <br/> - 789 <br/> - 'rgb(119, 136, 153)' <br/> - '119,136,153' <br/> - 'hsl(210, 14.3%, 53.3%)' Alpha transparency is also supported: <br/> - '#77889980' <br/> - 'rgba(119, 136, 153, 0.5)' <br/> - 'hsla(210, 14.3%, 53.3%, 50%)'</dd>
</dl>
