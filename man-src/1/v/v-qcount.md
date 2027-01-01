---
title: "v.qcount(1)"
name: "v-qcount"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-qcount/"
description: "v.qcount – Indices for quadrat counts of vector point lists."
---

<p><i></i><b>v.qcount</b> - Indices for quadrat counts of vector point lists.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, point pattern</p> <h2>SYNOPSIS</h2>
<p>v.qcount v.qcount --help v.qcount [-g] input=name [layer=string] [output=name] nquadrats=integer radius=float [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print results in shell script style</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output quadrat centers map (number of points is written as category)</dd> 
<dt><b>nquadrats</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of quadrats</dd> 
<dt><b>radius</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Quadrat radius</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.qcount</i> computes six different quadrat count statistics that provide a measure of how much an user defined point pattern departs from a complete spatial random point pattern.</p>
<p>Points are distributed following a complete spatial randomness (CSR) pattern if events are equally likely to occur anywhere within an area. There are two types departure from a CSR: regularity and clustering. Figure 1 gives an example of a complete random, regular and a clustered pattern. <br/> <i>Figure 1: Realization of two-dimensional Poisson processes of 50 points on</i> <i>the unit square exhibiting (a) complete spatial randomness, (b) regularity, and</i> <i>(c) clustering.</i></p>
<p>Various indices and statistics measure departure from CSR. The <i>v.qcount</i> function implements six different <i>quadrat count</i> indices that are described in Cressie (1991; p. 590-591)[1] and in Ripley (1981; p. 102-106)[2] and summarized in Table 1. <br/> <i>Table 1: Indices for Quadrat Count Data. Adapted from</i> <i>Cressie [1], this table shows the statistics computed for the</i> <i>quadrats in Figure 2.</i></p>
<p>These indices are computed as follows: <i>v.qcount</i> chooses <b>nquadrads</b> circular quadrats of radius <b>radius</b> such that they are completely within the bounds of the current region and no two quadrats overlap. The number of points falling within each quadrat are counted and indices are calculated to estimate the departure of point locations from complete spatial randomness. This is illustrated in Figure 2. <br/> <i>Figure 2: Randomly placed quadrats (n = 100) with 584 sample points.</i></p>
<p>The number of points is written as category to the <b>output</b> map (and not to an attribute table).</p> <h2>NOTES</h2>
<p>This program may not work properly with lat-long data. It uses <i>hypot()</i> in two files: <i>count.c</i> and <i>findquads.c</i>.</p> <h2>KNOWN ISSUES</h2>
<p>Timestamp not working for header part of counts output. (2000-10-28)</p> <h2>REFERENCES</h2>
<p><b>General references include:</b></p>
<p>[1] Noel A. C. Cressie. <i>Statistics for Spatial Data</i>. Wiley Series in Probability and Mathematical Statistics. John Wiley &amp; Sons, New York, NY, 1st edition, 1991.</p>
<p>[2] Brian D. Ripley. <i>Spatial Statistics</i>. John Wiley \&amp; Sons, New York, NY, 1981.</p>
<p><b>References to the indices include:</b></p>
<p>[3] R. A. Fisher, H. G. Thornton, and W. A. Mackenzie. The accuracy of the plating method of estimating the density of bacterial populations. <i>Annals of Applied Biology</i>, 9:325-359, 1922.</p>
<p>[4] F. N. David and P. G. Moore. Notes on contagious distributions in plant populations. <i>Annals of Botany</i>, 18:47-53, 1954.</p>
<p>[5] J. B. Douglas. Clustering and aggregation. <i>Sankhya B</i>, 37:398-417, 1975.</p>
<p>[6] M. Lloyd. Mean crowding. <i>Journal of Animal Ecology</i>, 36:1-30, 1967.</p>
<p>[7] M. Morista. Measuring the dispersion and analysis of distribution patterns. <i>Memoires of the Faculty of Science, Kyushu University, Series E.</i> <i>Biology</i>, 2:215-235, 1959.</p>
<p><b>A more detailed background is given in the tutorial:</b></p>
<p>[8] James Darrell McCauley 1993. Complete Spatial Randomness and Quadrat Methods - GRASS Tutorial on v.qcount</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.random,</i> <i>v.distance,</i> <i>v.neighbors,</i> <i>v.perturb</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Darrell McCauley <br/> when he was at: Agricultural Engineering Purdue University</p>
<p>Modified for GRASS 5.0 by Eric G. Miller (2000-10-28) <br/> Modified for GRASS 5.7 by R. Blazek (2004-10-14)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.qcount source code (history)</p>
<p>Latest change: Tuesday Feb 25 14:08:58 2025 in commit: 429a8843c38637325f11575789155d5888d03270</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
