---
title: "v.kcv(1)"
name: "v-kcv"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-kcv/"
description: "v.kcv – Randomly partition points into test/train sets."
---

<p><i></i><b>v.kcv</b> - Randomly partition points into test/train sets.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, points, point pattern, sampling</p> <h2>SYNOPSIS</h2>
<p>v.kcv v.kcv --help v.kcv map=name [layer=string] npartitions=integer [column=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>npartitions</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of partitions <br/> Must be &gt; 1</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name for new column to which partition number is written <br/> Default: <i>part</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.kcv</i> randomly divides a points lists into <i>k</i> sets of test/train data (for <b>npartitions</b>-fold <b>c</b>ross <b>v</b>alidation). Test partitions are mutually exclusive. That is, a point will appear in only one test partition and <i>k-1</i> training partitions. The module generates a random point using the selected random number generator and then finds the closest point to it. This site is removed from the candidate list (meaning that it will not be selected for any other test set) and saved in the first test partition file. This is repeated until enough points have been selected for the test partition. The number of points chosen for test partitions depends upon the number of sites available and the number of partitions chosen (this number is made as consistent as possible while ensuring that all sites will be chosen for testing). This process of filling up a test partition is done <i>k</i> times.</p> <h2>NOTES</h2>
<p>An ideal random sites generator will follow a Poisson distribution and will only be as random as the original sites. This module simply divides vector points up in a random manner.</p>
<p>Be warned that random number generation occurs over the intervals defined by the current region of the map.</p>
<p>This program may not work properly with Lat-long data.</p> <h2>EXAMPLES</h2>
<p>All examples are based on the North Carolina sample dataset. <br/>
</p>
<pre>g.copy vect=geonames_wake,my_geonames_wake
v.kcv map=my_geonames_wake column=part npartitions=10
</pre>

<pre>g.copy vect=geodetic_pts,my_geodetic_pts
v.kcv map=my_geodetic_pts column=part npartitions=10
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.random,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Darrell McCauley, <br/> when he was at: Agricultural Engineering Purdue University</p>
<p>27 Jan 1994: fixed RAND_MAX for Solaris 2.3 <br/> 13 Sep 2000: released under GPL <br/> Updated to 5.7 Radim Blazek 10 / 2004 <br/> OGR support by Martin Landa (2009) <br/> Speed-up by Jan Vandrol and Jan Ruzicka (2013)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.kcv source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
