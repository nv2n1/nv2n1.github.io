---
title: "i.oif(1)"
name: "i-oif"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-oif/"
description: "i.oif – Calculates Optimum-Index-Factor table for spectral bands"
---

<p><i></i><b>i.oif</b> - Calculates Optimum-Index-Factor table for spectral bands</p> <h2>KEYWORDS</h2>
<p>imagery, multispectral, statistics</p> <h2>SYNOPSIS</h2>
<p>i.oif i.oif --help i.oif [-gs] input=name[,name,...] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print in shell script style</dd> 
<dt><b>-s</b></dt> 
<dd>Process bands serially (default: run in parallel)</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.oif</i> calculates the Optimum Index Factor for multi-spectral satellite imagery.</p>
<p>The Optimum Index Factor (OIF) determines the three-band combination that maximizes the variability (information) in a multi-spectral scene. The index is a ratio of the total variance (standard deviation) within and the correlation between all possible band combinations. The bands that comprise the highest scoring combination from <i>i.oif</i> are used as the three color channels required for <i>d.rgb</i> or <i>r.composite</i>.</p>
<p>The analysis is saved to a file in the current directory called &quot;i.oif.result&quot;.</p> <h2>NOTES</h2>
<p>Landsat 1-7 TM: Colour Composites in BGR order as important Landsat TM band combinations (example: 234 in BGR order means: B=2, G=3, R=4):</p> <ul> <li>123: near natural (&quot;true&quot;) colour; however, because of correlation of the 3 bands in visible spectrum, this combination contains not much more info than is contained in single band.</li> <li>234: sensitive to green vegetation (portrayed as red), coniferous as distinctly darker red than deciduous forests. Roads and water bodies are clear.</li> <li>243: green vegetation is green but coniferous forests aren’t as clear as the 234 combination.</li> <li>247: one of the best for info pertaining to forestry. Good for operation scale mapping of recent harvest areas and road construction.</li> <li>345: contains one band from each of the main reflective units (vis, nir, shortwave infra). Green vegetation is green and the shortwave band shows vegetational stress and mortality. Roads are less evident as band 3 is blue.</li> <li>347: similar to 345 but depicts burned areas better.</li> <li>354: appears more like a colour infrared photo.</li> <li>374: similar to 354.</li> <li>457: shows soil texture classes (clay, loam, sandy).</li>
</ul> <p>By default the module will calculate standard deviations for all bands in parallel. To run serially use the <b>-s</b> flag. If the WORKERS environment variable is set, the number of concurrent processes will be limited to that number of jobs.</p> <h2>EXAMPLE</h2>
<p>North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
i.oif input=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70
</pre> <h2>REFERENCES</h2>
<p>Jensen, 1996. Introductory digital image processing. Prentice Hall, p.98. ISBN 0-13-205840-5</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rgb,</i> <i>r.composite,</i> <i>r.covar,</i> <i>r.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler, ITC-Irst, Trento, Italy <br/> Updated to GRASS 5.7 by Michael Barton, Arizona State University</p> <h2>SOURCE CODE</h2>
<p>Available at: i.oif source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
