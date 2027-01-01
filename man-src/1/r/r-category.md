---
title: "r.category(1)"
name: "r-category"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-category/"
description: "r.category – Manages category values and labels associated with user-specified raster map layers."
---

<p><i></i><b>r.category</b> - Manages category values and labels associated with user-specified raster map layers.</p> <h2>KEYWORDS</h2>
<p>raster, category</p> <h2>SYNOPSIS</h2>
<p>r.category r.category --help r.category map=name [cats=range[,range,...]] [values=float[,float,...]] [separator=character] [raster=name] [rules=name] [format=string] [label_format=string] [coefficients=mult1,offset1,mult2,offset2] [color_format=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of raster map</dd> 
<dt><b>cats</b>=<i>range[,</i><i>range</i>,...]</dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>values</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Comma separated value list <br/> Example: 1.4,3.8,13</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>tab</i></dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Raster map from which to copy category table</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>File containing category label rules (or &quot;-&quot; to read from stdin)</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Output format (’plain’, ’json’) <br/> When the value is not ’plain’ or ’json’, the value is used as a default label or format string for dynamic labeling. This usage is deprecated and will be removed in a future release. Use parameter ’label_format’ instead.</dd> 
<dt><b>label_format</b>=<i>string</i></dt> 
<dd>Default label or format string for dynamic labeling <br/> Used when no explicit label exists for the category</dd> 
<dt><b>coefficients</b>=<i>mult1,offset1,mult2,offset2</i></dt> 
<dd>Dynamic label coefficients <br/> Two pairs of category multiplier and offsets, for $1 and $2</dd> 
<dt><b>color_format</b>=<i>name</i></dt> 
<dd>Color format <br/> Color format for output values or none. <br/> Options: <i>none, rgb, hex, triplet, hsv</i> <br/> Default: <i>none</i> <br/> <b>rgb</b>: output color in RGB format <br/> <b>hex</b>: output color in HEX format <br/> <b>triplet</b>: output color in colon-separated RGB format <br/> <b>hsv</b>: output color in HSV format (experimental)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.category</i> prints the category values and labels for the raster map layer specified by <b>map=</b><i>name</i> to standard output. You can also use it to set category labels for a raster map.</p>
<p>The user can specify all needed parameters on the command line, and run the program non-interactively. If the user does not specify any categories (e.g., using the optional <b>cats=</b><i>range</i>[,<i>range</i>,...] argument), then all the category values and labels for the named raster map layer that occur in the map are printed. The entire <i>map</i> is read using <i>r.describe</i>, to determine which categories occur in the <i>map</i>. If a listing of categories is specified, then the labels for those categories only are printed. The <i>cats</i> may be specified as single category values, or as ranges of values. The user may also (optionally) specify that a field separator other than a space or tab be used to separate the category value from its corresponding category label in the output, by using the <b>separator=</b><i>character</i>|<i>space</i>|<i>tab</i> option (see example below). If no field separator is specified by the user, a tab is used to separate these fields in the output, by default.</p>
<p>The output is sent to standard output in the form of one category per line, with the category value first on the line, then an ASCII TAB character (or whatever single character or space is specified using the <b>separator</b> parameter), then the label for the category.</p> <h2>NOTES</h2>
<p>Any ASCII TAB characters which may be in the label are replaced by spaces.</p>
<p>The output from <i>r.category</i> can be redirected into a file, or piped into another program.</p> <h3>Input from a file</h3>
<p>The <b>rules</b> option allows the user to assign category labels from values found in a file (without header). The label can refer to a single category, range of categories, floating point value, or a range of floating point values. The format is given as follows (when separator is set to colon; no white space must be used after the separator): <br/>
</p>
<pre>cat:Label
val1:val2:Label
</pre>
<p>If the filename is given as &quot;-&quot;, the category labels are read from stdin</p> <h3>Default and dynamic category labels</h3>
<p>Default and dynamic category labels can be created for categories that are not explicitly labeled. The coefficient line can be followed by explicit category labels which override the format label generation. <br/>
</p>
<pre>   0:no data
   2:	.
   5:	.		      ## explicit category labels
   7:	.
</pre>
<p>explicit labels can be also of the form: <br/>
</p>
<pre>   5.5:5:9 label description
   or
   15:30  label description
</pre>
<p>In the format line</p> <ul> <li>$1 refers to the value num*5.0+1000 (ie, using the first 2 coefficients)</li> <li>$2 refers to the value num*5.0+1005 (ie, using the last 2 coefficients)</li>
</ul><p>$1.2 will print $1 with 2 decimal places.</p><p>Also, the form $?xxx$yyy$ translates into yyy if the category is 1, xxx otherwise. The $yyy$ is optional. Thus</p>
<p>$1 meter$?s</p>
<p>will become: <br/> 1 meter (for category 1) <br/> 2 meters (for category 2), etc.</p>
<p>format=’Elevation: $1.2 to $2.2 feet’ ## Format Statement <br/> coefficients=&quot;5.0,1000,5.0,1005&quot;	## Coefficients</p>
<p>The format and coefficients above would be used to generate the following statement in creation of the format appropriate category string for category &quot;num&quot;:</p>
<p>sprintf(buff,&quot;Elevation: %.2f to %.2f feet&quot;, num*5.0+1000, num*5.0*1005)</p>
<p>Note: while both the format and coefficient lines must be present a blank line for the format string will effectively suppress automatic label generation.</p>
<p>To use a &quot;$&quot; in the label without triggering the plural test, put &quot;$$&quot; in the format string.</p>
<p>Use ’single quotes’ when using a &quot;$&quot; on the command line to avoid unwanted shell substitution.</p> <h2>EXAMPLES</h2>
<p>North Carolina sample dataset:</p> <h3>Printing categories</h3>
<pre>r.category map=landclass96
1	developed
2	agriculture
3	herbaceous
4	shrubland
5	forest
6	water
7	sediment
</pre>
<p>prints the values and labels associated with all of the categories in the <i>landclass96</i> raster map layer.</p>

<pre>r.category map=landclass96 cats=2,5-7
2	agriculture
5	forest
6	water
7	sediment
</pre><p>prints only the category values and labels for <i>landclass96</i> map layer categories 2 and 5 through 7.</p>
<pre>r.category map=landclass96 cats=3,4 separator=comma
3,herbaceous
4,shrubland
</pre><p>prints the values and labels for <i>landclass96</i> map layer categories 3 and 4, but uses &quot;,&quot; (instead of a tab) as the character separating the category values from the category values in the output.</p>
<pre>r.category map=landclass96 cats=3,4 format=json
</pre><p>generates the following JSON output:
</p><pre>[
    {
        &quot;category&quot;: 3,
        &quot;label&quot;: &quot;herbaceous&quot;
    },
    {
        &quot;category&quot;: 4,
        &quot;label&quot;: &quot;shrubland&quot;
    }
]
</pre> <h3>Adding categories</h3>
<p>Example for defining new category labels, using a colon as separator: <br/>
</p>
<pre>r.category diseasemap separator=&quot;:&quot; rules=- &lt;&lt; EOF
1:potential absence
2:potential presence
EOF
</pre>
<p>This sets the category values 1 and 2 to respective text labels. Alternatively, the rules can be stored in an ASCII text file and loaded via the <i>rules</i> parameter.</p> <h2>SEE ALSO</h2>
<p>UNIX Manual entries for <i>awk</i> and <i>sort</i></p>
<p><i></i> <i>d.what.rast,</i> <i>r.coin,</i> <i>r.describe,</i> <i>r.support</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Hamish Bowman, University of Otago, New Zealand (label creation options)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.category source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
