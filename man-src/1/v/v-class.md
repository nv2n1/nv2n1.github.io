---
title: "v.class(1)"
name: "v-class"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-class/"
description: "v.class – Classifies attribute data, e.g. for thematic mapping"
---

<p><i></i><b>v.class</b> - Classifies attribute data, e.g. for thematic mapping</p> <h2>KEYWORDS</h2>
<p>vector, classification, attribute table, statistics</p> <h2>SYNOPSIS</h2>
<p>v.class v.class --help v.class [-b] map=name [layer=string] column=name [where=sql_query] algorithm=string nbclasses=integer [separator=character] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Print only class breaks (without min and max)</dd> 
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
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Column name or expression</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>algorithm</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Algorithm to use for classification <br/> Options: <i>int, std, qua, equ, dis</i> <br/> <b>int</b>: simple intervals <br/> <b>std</b>: standard deviations <br/> <b>qua</b>: quantiles <br/> <b>equ</b>: equiprobable (normal distribution) <br/> <b>dis</b>: discontinuities</dd> 
<dt><b>nbclasses</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of classes to define <br/> Options: <i>2-</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator for printing output <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>comma</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json, list</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>list</b>: List of class breaks values</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.class</i> classifies vector attribute data into classes, for example for thematic mapping. Classification can be on a column or on an expression including several columns, all in the table linked to the vector map. The user indicates the number of classes desired and the algorithm to use for classification. Several algorithms are implemented for classification: equal interval, standard deviation, quantiles, equal probabilities, and a discontinuities algorithm developed by Jean-Pierre Grimmeau at the Free University of Brussels (ULB). It can be used to pipe class breaks into thematic mapping modules such as <i>d.vect.thematic</i> (see example below);</p> <h2>NOTES</h2>
<p>The <i>equal interval</i> algorithm simply divides the range max-min by the number of breaks to determine the interval between class breaks.</p>
<p>The <i>quantiles</i> algorithm creates classes which all contain approximately the same number of observations.</p>
<p>The <i>standard deviations</i> algorithm creates class breaks which are a combination of the mean +/- the standard deviation. It calculates a scale factor (&lt;1) by which to multiply the standard deviation in order for all of the class breaks to fall into the range min-max of the data values.</p>
<p>The <i>equiprobabilites</i> algorithm creates classes that would be equiprobable if the distribution was normal. If some of the class breaks fall outside the range min-max of the data values, the algorithm prints a warning and reduces the number of breaks, but the probabilities used are those of the number of breaks asked for.</p>
<p>The <i>discont</i> algorithm systematically searches discontinuities in the slope of the cumulative frequencies curve, by approximating this curve through straight line segments whose vertices define the class breaks. The first approximation is a straight line which links the two end nodes of the curve. This line is then replaced by a two-segmented polyline whose central node is the point on the curve which is farthest from the preceding straight line. The point on the curve furthest from this new polyline is then chosen as a new node to create break up one of the two preceding segments, and so forth.</p>
<p>The problem of the difference in terms of units between the two axes is solved by rescaling both amplitudes to an interval between 0 and 1. In the original algorithm, the process is stopped when the difference between the slopes of the two new segments is no longer significant (alpha = 0.05). As the slope is the ratio between the frequency and the amplitude of the corresponding interval, i.e. its density, this effectively tests whether the frequencies of the two newly proposed classes are different from those obtained by simply distributing the sum of their frequencies amongst them in proportion to the class amplitudes. In the GRASS implementation, the algorithm continues, but a warning is printed.</p> <h2>EXAMPLE</h2>
<p>Classify column pop of map communes into 5 classes using quantiles: <br/>
</p>
<pre>v.class map=communes column=pop algo=qua nbclasses=5
</pre>
<p>This example uses population and area to calculate a population density and to determine the density classes: <br/>
</p>
<pre>v.class map=communes column=pop/area algo=std nbclasses=5
</pre>
<p>The following example uses the output of d.class and feeds it directly into <i>d.vect.thematic</i>: <br/>
</p>
<pre>d.vect.thematic -l map=communes2 column=pop/area \
    breaks=`v.class -g map=communes2 column=pop/area algo=std nbcla=5` \
    colors=0:0:255,50:100:255,255:100:50,255:0:0,156:0:0
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.univar,</i> <i>d.vect.thematic</i> <i></i></p> <h2>AUTHOR</h2>
<p>Moritz Lennert</p> <h2>SOURCE CODE</h2>
<p>Available at: v.class source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
