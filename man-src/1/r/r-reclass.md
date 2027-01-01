---
title: "r.reclass(1)"
name: "r-reclass"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-reclass/"
description: "r.reclass – Reclassify raster map based on category values. Creates a new raster map whose category values are based upon a reclassification of the categories in an existing raster map."
---

<p><i></i><b>r.reclass</b> - Reclassify raster map based on category values. <br/> Creates a new raster map whose category values are based upon a reclassification of the categories in an existing raster map.</p> <h2>KEYWORDS</h2>
<p>raster, reclassification</p> <h2>SYNOPSIS</h2>
<p>r.reclass r.reclass --help r.reclass input=name output=name rules=name [title=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of raster map to be reclassified</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>rules</b>=<i>name</i> <b>[required]</b></dt> 
<dd>File containing reclass rules <br/> ’-’ for standard input</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.reclass</i> creates an <i>output</i> map layer based on an <i>input</i> integer raster map layer. The output map layer will be a reclassification of the input map layer based on reclass rules input to <i>r.reclass</i>, and can be treated in much the same way that raster maps are treated. A <i>TITLE</i> for the output map layer may be (optionally) specified by the user.</p>
<p>The reclass rules are read from standard input (i.e., from the keyboard, redirected from a file, or piped through another program).</p>
<p>Before using <i>r.reclass</i> the user must know the following:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The new categories desired; and, which old categories fit into which new categories.</dd> 
<dt><b>2</b></dt> 
<dd>The names of the new categories.</dd>
</dl> <h2>NOTES</h2>
<p>In fact, the <i>r.reclass</i> program does <i>not</i> generate any new raster map layers (in the interests of disk space conservation). Instead, a <b>reclass table</b> is stored which will be used to reclassify the original raster map layer each time the new (reclassed) map name is requested. As far as the user (and programmer) is concerned, that raster map has been created.</p>
<p><i>r.reclass</i> only works on an <i>integer</i> input raster map; if the input map is instead floating point data, you must multiply the input data by some factor to achieve whole number input data, otherwise <i>r.reclass</i> will round the raster values down to the next integer.</p>
<p>Also note that although the user can generate a <i>r.reclass</i> map which is based on another <i>r.reclass</i> map, the new <i>r.reclass</i> map will be stored in GRASS as a reclass of the <i>original</i> raster map on which the first reclassed map was based. Therefore, while GRASS allows the user to provide <i>r.reclass</i> map layer information which is based on an already reclassified map (for the user’s convenience), no <i>r.reclass</i> map layer (i.e., <i>reclass table</i>) will ever be <i>stored</i> as a <i>r.reclass</i> of a <i>r.reclass</i>.</p>
<p>To convert a reclass map to a regular raster map layer, set your geographic region settings to match the settings in the header for the reclass map (with &quot;g.region raster=reclass_map&quot;, or viewable by running <i>r.info</i>) and then run <i>r.resample</i>.</p>
<p><i>r.mapcalc</i> can be used to convert a reclass map to a regular raster map layer as well: <br/>
</p>
<pre>  r.mapcalc &quot;raster_map = reclass_map&quot;
</pre>
<p>where <i>raster_map</i> is the name to be given to the new raster map, and <i>reclass_map</i> is an existing reclass map.</p>
<p>Because <i>r.reclass</i> generates internally simply a table by referencing some original raster map layer rather than creating a full new reclassed raster map layer, a <i>r.reclass</i> map layer will no longer be accessible if the original raster map layer, upon which it was based, is later removed. Therefore, attempting to remove a raster map layer from which a <i>r.reclass</i> has been derived is only possible if the original map is removed first. Alternatively, a <i>r.reclass</i> map can be removed including its base map by using</p>
<p><i>g.remove</i>’s <b>-b</b> flag.</p>
<p>A <i>r.reclass</i> map is not a true raster map layer. Rather, it is a table of reclassification values which reference the input raster map layer. Therefore, users who wish to retain reclassified map layers must also save the original input raster map layers from which they were generated. Alternatively <i>r.recode</i> can be used.</p>
<p>Category values which are not explicitly reclassified to a new value by the user will be reclassified to NULL.</p> <h3>Reclass Rules</h3>
<p>Each line of input must have the following format: <br/> <b>input_categories=</b><i>output_category </i>[<i>label</i>]</p>
<p>where each line of input specifies the category values in the input raster map layer to be reclassified to the new <i>output_category</i> category value. Specification of a <i>label</i> to be associated with the new output map layer category is optional. If specified, it is recorded as the category label for the new category value. The equal sign = is required. The <i>input_category(ies)</i> may consist of single category values or a range of such values in the format &quot;<i>low</i> thru <i>high</i>.&quot; The word &quot;thru&quot; must be present.</p>
<p>To include all (remaining) values the asterix &quot;*&quot; can be used. This rule has to be set as last rule. No further rules are accepted after setting this rule. The special rule &quot;* = *&quot; specifies that all categories not explicitly set by one of the above rules should be passed through unaltered instead of being set to NULL.</p>
<p>Categories to become no data are specified by setting the output category value to &quot;NULL&quot;.</p>
<p>A line containing only the word <b>end</b> terminates the input.</p> <h2>EXAMPLES</h2> <h3>Reclass rules examples</h3>
<p>The following examples may help clarify the reclass rules.</p>
<p>The first example reclassifies categories 1, 2 and 3 in the input raster map layer &quot;roads&quot; to category 1 with category label &quot;good quality&quot; in the output map layer, and reclassifies input raster map layer categories 4 and 5 to category 2 with the label &quot;poor quality&quot; in the output map layer. <br/>
</p>
<pre>    1 2 3   = 1    good quality
    4 5     = 2    poor quality
</pre>
<p>The following example reclassifies categories 1, 3 and 5 in the input raster map layer to category 1 with category label &quot;poor quality&quot; in the output map layer, and reclassifies input raster map layer categories 2, 4, and 6 to category 2 with the label &quot;good quality&quot; in the output map layer. All other values are reclassified to NULL. <br/>
</p>
<pre>    1 3 5   = 1    poor quality
    2 4 6   = 2    good quality
    *       = NULL
</pre>
<p>The following example reclassifies input raster map layer categories 1 thru 10 to output map layer category 1, input map layer categories 11 thru 20 to output map layer category 2, and input map layer categories 21 thru 30 to output map layer category 3, all without labels. The range from 30 to 40 is reclassified as NULL. <br/>
</p>
<pre>     1 thru 10	= 1
    11 thru 20	= 2
    21 thru 30	= 3
    30 thru 40  = NULL
</pre>
<p>The following example shows overlapping rules. Subsequent rules override previous rules. Therefore, the below example reclassifies input raster map layer categories 1 thru 19 and 51 thru 100 to category 1 in the output map layer, input raster map layer categories 20 thru 24 and 26 thru 50 to the output map layer category 2, and input raster map layer category 25 to the output category 3. <br/>
</p>
<pre>     1 thru 100	= 1    poor quality
    20 thru 50	= 2    medium quality
    25	        = 3    good quality
</pre>
<p>The previous example could also have been entered as: <br/>
</p>
<pre>     1 thru 19  51 thru 100	= 1    poor quality
    20 thru 24  26 thru 50	= 2    medium quality
    25				= 3    good quality
</pre><p>or as:
</p><pre>     1 thru 19	 = 1    poor quality
    51 thru 100	 = 1
    20 thru 24	 = 2
    26 thru 50	 = 2    medium quality
    25		 = 3    good quality
</pre>
<p>The final example was given to show how the labels are handled. If a new category value appears in more than one rule (as is the case with new category values 1 and 2), the last label which was specified becomes the label for that category. In this case the labels are assigned exactly as in the two previous examples.</p> <h3>Usage example</h3>
<p>In this example, the 21 classes of the landuse map (North Carolina sample dataset) are simplified to 7 classes: <br/>
</p>
<pre>r.category landuse96_28m
0	not classified
1	High Intensity Developed
2	Low Intensity Developed
3	Cultivated
[...]
20	Water Bodies
21      Unconsolidated Sediment
# use this command or save rules with editor in textfile &quot;landuserecl.txt&quot;
echo &quot;0 = NULL
1 2     = 1 developed
3       = 2 agriculture
4 6     = 3 herbaceous
7 8 9   = 4 shrubland
10 thru 18 = 5 forest
20      = 6 water
21      = 7 sediment&quot; &gt; landuserecl.txt
r.reclass input=landuse96_28m output=landclass96_recl \
  rules=landuserecl.txt \
  title=&quot;Simplified landuse classes 1996&quot;
# verify result
r.category landuse96_recl
1	developed
2	agriculture
3	herbaceous
4	shrubland
5	forest
6	water
7	sediment
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.recode,</i> <i>r.resample,</i> <i>r.rescale</i> <i></i></p> <h2>AUTHORS</h2>
<p>James Westervelt, <br/> Michael Shapiro <br/> U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.reclass source code (history)</p>
<p>Latest change: Thursday Oct 02 20:33:35 2025 in commit: a96599bff9b113e95a0c989d980806e206f2f090</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
