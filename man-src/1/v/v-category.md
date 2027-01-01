---
title: "v.category(1)"
name: "v-category"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-category/"
description: "v.category – Attaches, deletes or reports vector categories to/from/of map geometry."
---

<p><i></i><b>v.category</b> - Attaches, deletes or reports vector categories to/from/of map geometry.</p> <h2>KEYWORDS</h2>
<p>vector, category, layer</p> <h2>SYNOPSIS</h2>
<p>v.category v.category --help v.category [-gt] input=name [layer=string[,string,...]] [type=string[,string,...]] [ids=range] [output=name] option=string [cat=integer] [step=integer] format=name [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>CSV style output, currently only for report [deprecated] <br/> Format: layer type count min max. This flag is deprecated and will be removed in a future release. Use format=csv instead.</dd> 
<dt><b>-t</b></dt> 
<dd>Do not copy attribute table(s)</dd> 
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
<dt><b>layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel</i> <br/> Default: <i>point,line,centroid,face</i></dd> 
<dt><b>ids</b>=<i>range</i></dt> 
<dd>Feature ids (by default all features are processed) <br/> Example: 1,3,7-9,13</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map</dd> 
<dt><b>option</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Action to be done <br/> Options: <i>add, del, chlayer, sum, report, print, layers, transfer</i> <br/> <b>add</b>: add a category to features without category in the given layer <br/> <b>del</b>: delete category (cat=-1 to delete all categories of given layer) <br/> <b>chlayer</b>: change layer number (e.g. layer=3,1 changes layer 3 to layer 1) <br/> <b>sum</b>: add the value specified by cat option to the current category value <br/> <b>report</b>: print report (statistics), in CSV style: layer type count min max <br/> <b>print</b>: print category values, layers are separated by ’|’, more cats in the same layer are separated by ’/’ <br/> <b>layers</b>: print only layer numbers <br/> <b>transfer</b>: copy values from one layer to another (e.g. layer=1,2,3 copies values from layer 1 to layer 2 and 3)</dd> 
<dt><b>cat</b>=<i>integer</i></dt> 
<dd>Category value <br/> Default: <i>1</i></dd> 
<dt><b>step</b>=<i>integer</i></dt> 
<dd>Category increment <br/> Default: <i>1</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.category</i> attaches, copies, deletes or reports categories to/from/of vector geometry objects. Further on, <i>v.category</i> adds a number given by the <i>cat</i> option to categories of the selected layer. These categories (IDs) are used to assign IDs or to group geometry objects into categories (several different geometry objects share the same category). These categories are also used to link geometry object(s) to attribute records (from an attribute table linked to vector map).</p> <h2>NOTES</h2>
<p>Use <i>v.to.db</i> to upload related categories to a linked attribute table.</p>
<p>The <b>type</b> parameter specifies the type of geometry objects to which the category is added; it is similar to an input filter - only the geometry specified in ’type’ is processed.</p>
<p>If the <b>type</b> parameter is set to <b>centroid</b> and the <b>option</b> parameter set to <b>add</b>, new categories will be added to existing centroids. Note however, that new centroids cannot be created this way. To do so, they must be added manually using <i>wxGUI vector</i> <i>digitizer</i> or by running <i>v.category</i> with the type parameter set to area.</p>
<p>If categories are copied with <i>option=transfer</i>, a warning is issued if categories already exit in the layer they are copied to. In this case the user must make sure beforehand that copying categories from one layer to another layer does not cause undesired grouping of different geometry objects into the same categories. This can be avoided by specifying only one <i>layer</i>. The module will then find the next free layer number and copy categories to there. The new layer number is reported at the end.</p>
<p>Areas are a special case because it is impossible to attach a cat to an area without a centroid; in this case, the module places new centroids in areas automatically for <b>type=area</b>.</p>
<p>The <b>cat</b> parameter is only used with <b>option</b>=<i>add</i>, <b>option</b>=<i>sum</i> and <b>option</b>=<i>del</i>.</p>
<p>Categories can be deleted for the given layer with <i>option=del</i>. If <b>cat</b> is set to <i>-1</i>, all categories for the given layer are deleted. If <b>cat</b> is zero or positive, only this category value will be deleted. By default, <b>cat</b> is set to <i>1</i> which means that only categories of value <i>1</i> will be deleted.</p>
<p>With <b>option=report</b>, the module reports for each layer and type the total number of categories, the minimum and the maximum category number. If there are e.g. two lines with line 1 having category 1 and line 1 having categories 1 and 2, then there are a total of three category values with minimum 1 and maximum 2.</p>
<p>The <b>ids</b> parameter specifies the list of feature IDs to which the operation is performed; by default, all vector feature ids are processed. The <i>feature ID</i> is an internal (unique) geometry ID that all vector primitives possess, and is separate from any category the feature may also possess. Use <br/>
</p>
<pre>  <i>v.edit</i> map=inputname tool=select
</pre><p>to find out the geometry ids of certain features.</p><h2>EXAMPLES</h2> <h3>Report vector categories</h3>
<pre>v.category input=testmap option=report
LAYER/TABLE 1/testmap:
type       count        min        max
point          0          0          0
line        1379          1       1379
boundary       0          0          0
centroid       0          0          0
area           0          0          0
all         1379          1       1379
</pre>
<p>Report vector categories in JSON format: <br/>
</p>
<pre>v.category input=testmap option=report format=json
</pre><pre>[
  {
      &quot;type&quot;: &quot;line&quot;,
      &quot;layer&quot;: 1,
      &quot;count&quot;: 1379,
      &quot;min&quot;: 1,
      &quot;max&quot;: 1379
  },
  {
      &quot;type&quot;: &quot;all&quot;,
      &quot;layer&quot;: 1,
      &quot;count&quot;: 1379,
      &quot;min&quot;: 1,
      &quot;max&quot;: 1379
  }
]
</pre> <h3>Delete all vector categories in layer 1</h3>
<pre>v.category input=testmap output=outmap option=del cat=-1
</pre> <h3>Add vector categories in layer 1 with step=2</h3>
<pre>v.category input=outmap output=stepmap option=add step=2
# report
v.category input=stepmap option=report
LAYER/TABLE 1/outmap:
type       count        min        max
point          0          0          0
line        1379          1       2757
boundary       0          0          0
centroid       0          0          0
area           0          0          0
all         1379          1       2757
</pre> <h3>Add categories/centroids to a vector map without categories</h3>
<pre>v.category input=wkt output=wktnew option=add
</pre>
<p>Results can be tested using <i>d.what.vect</i>.</p> <h3>Copy categories from layer 1 to layer 2,3,4,5,6,7 and 8</h3>
<p>Existing layer will be overwritten, non-existing will be created. <br/>
</p>
<pre>v.category input=observer output=observer_new option=transfer layer=1,2,3,4,5,6,7,8
</pre> <h3>Print vector categories of given layer</h3>
<p>Print vector categories from the first layer, only for feature ids 1-50. <br/>
</p>
<pre>v.category input=roads option=print layer=1 id=1-50
</pre>
<p>Print vector categories from the first layer, only for feature ids 1-50 in JSON format. <br/>
</p>
<pre>v.category input=roads option=print layer=1 id=1-50 format=json
</pre> <h3>Print only layer numbers in JSON format</h3>
<pre>v.category input=roads option=layers format=json
</pre> <h3>Using v.category JSON output with pandas</h3>
<p>Using report option in JSON format with pandas: <br/>
</p>
<pre>import grass.script as gs
import pandas as pd
# Run v.category command with report option.
data = gs.parse_command(
    &quot;v.category&quot;,
    input=&quot;bridges&quot;,
    option=&quot;report&quot;,
    format=&quot;json&quot;,
)
df = pd.DataFrame(data)
print(df)
</pre><pre>    type  layer  count  min    max
0  point      1  10938    1  10938
1    all      1  10938    1  10938
</pre>
<p>Using print option with the first layer, only for feature ids 1-5 in JSON format with pandas: <br/>
</p>
<pre>import grass.script as gs
import pandas as pd
# Run v.category command with print option.
data = gs.parse_command(
    &quot;v.category&quot;,
    input=&quot;bridges&quot;,
    option=&quot;print&quot;,
    ids=&quot;1-5&quot;,
    format=&quot;json&quot;,
)
df = pd.DataFrame(data)
print(df)
</pre><pre>    id  layer  category
0   1      1         1
1   2      1         2
2   3      1         3
3   4      1         4
4   5      1         5
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.centroids,</i> <i>v.db.connect,</i> <i>v.edit,</i> <i>v.to.db</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-irst, Trento, Italy <br/> Modified (the id parameter) by Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy, 2008/02</p> <h2>SOURCE CODE</h2>
<p>Available at: v.category source code (history)</p>
<p>Latest change: Tuesday Dec 23 01:01:29 2025 in commit: bd72a099936e70015686f5793bbc8eac9be0b901</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
