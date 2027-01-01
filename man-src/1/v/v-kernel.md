---
title: "v.kernel(1)"
name: "v-kernel"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-kernel/"
description: "v.kernel – Generates a raster density map from vector points map. Density is computed using a moving kernel. Optionally generates a vector density map on a vector network."
---

<p><i></i><b>v.kernel</b> - Generates a raster density map from vector points map. <br/> Density is computed using a moving kernel. Optionally generates a vector density map on a vector network.</p> <h2>KEYWORDS</h2>
<p>vector, kernel density, point density, heatmap, hotspot</p> <h2>SYNOPSIS</h2>
<p>v.kernel v.kernel --help v.kernel [-oqnm] input=name [net=name] [output=name] [net_output=name] radius=float [dsize=float] [segmax=float] [distmax=float] [multiplier=float] [node=string] [kernel=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-o</b></dt> 
<dd>Try to calculate an optimal radius with given ’radius’ taken as maximum (experimental)</dd> 
<dt><b>-q</b></dt> 
<dd>Only calculate optimal radius and exit (no map is written)</dd> 
<dt><b>-n</b></dt> 
<dd>In network mode, normalize values by sum of density multiplied by length of each segment. Integral over the output map then gives 1.0 * multiplier</dd> 
<dt><b>-m</b></dt> 
<dd>In network mode, multiply the result by number of input points</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map with training points</dd> 
<dt><b>net</b>=<i>name</i></dt> 
<dd>Name of input network vector map</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd> 
<dt><b>net_output</b>=<i>name</i></dt> 
<dd>Name for output vector density map <br/> Outputs vector map if network map is given</dd> 
<dt><b>radius</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Kernel radius in map units</dd> 
<dt><b>dsize</b>=<i>float</i></dt> 
<dd>Discretization error in map units <br/> Default: <i>0.</i></dd> 
<dt><b>segmax</b>=<i>float</i></dt> 
<dd>Maximum length of segment on network <br/> Default: <i>100.</i></dd> 
<dt><b>distmax</b>=<i>float</i></dt> 
<dd>Maximum distance from point to network <br/> Default: <i>100.</i></dd> 
<dt><b>multiplier</b>=<i>float</i></dt> 
<dd>Multiply the density result by this number <br/> Default: <i>1.</i></dd> 
<dt><b>node</b>=<i>string</i></dt> 
<dd>Node method <br/> Options: <i>none, split</i> <br/> Default: <i>none</i> <br/> <b>none</b>: No method applied at nodes with more than 2 arcs <br/> <b>split</b>: Equal split (Okabe 2009) applied at nodes</dd> 
<dt><b>kernel</b>=<i>string</i></dt> 
<dd>Kernel function <br/> Options: <i>uniform, triangular, epanechnikov, quartic, triweight, gaussian, cosine</i> <br/> Default: <i>gaussian</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.kernel</i> generates a raster density map from vector points data using a moving kernel. Available kernel density functions are <i>uniform, triangular, epanechnikov,</i> <i>quartic, triweight, gaussian, cosine</i>. The default function is <i>gaussian</i>.</p>
<p>The module can also generate a vector density map on a vector network. Conventional kernel functions produce biased estimates by overestimating the densities around network nodes, whereas the equal split method of Okabe et al. (2009) produces unbiased density estimates. The equal split method uses the kernel function selected with the <b>kernel</b> option and can be enabled with <b>node=split</b>.</p> <h2>NOTES</h2>
<p>The <b>multiplier</b> option is needed to overcome the limitation that the resulting density in case of a vector map output is stored as category (integer). The density result stored as category may be multiplied by this number.</p>
<p>For the <i>gaussian</i> kernel, standard deviation for the gaussian function is set to 1/4 of the radius.</p>
<p>With the <b>-o</b> flag (experimental) the command tries to calculate an optimal radius. The value of <i>radius</i> is taken as maximum value. The radius is calculated based on the gaussian function, using ALL points, not just those in the current region.</p> <h2>EXAMPLES</h2>
<p>Compute density of points (using vector map of schools from North Carolina sample dataset): <br/>
</p>
<pre>g.region region=wake_30m
v.kernel input=schools_wake output=schools_density radius=5000 multiplier=1000000
r.colors map=schools_density color=bcyr
</pre><p>School density</p> <h2>KNOWN ISSUES</h2>
<p>The module only considers the presence of points, but not (yet) any attribute values.</p> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>Okabe, A., Satoh, T., Sugihara, K. (2009). <i>A kernel density estimation</i> <i>method for networks, its computational method and a GIS-based tool</i>. <b>International Journal of Geographical Information Science</b>, Vol 23(1), pp. 7-32. <br/> DOI: 10.1080/13658810802475491</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>v.surf.rst</i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHORS</h2>
<p>Stefano Menegon, ITC-irst, Trento, Italy <br/> Radim Blazek (additional kernel density functions and network part)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.kernel source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
