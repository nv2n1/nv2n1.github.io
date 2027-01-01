---
title: "ogr_layer_algebra(1)"
name: "ogr_layer_algebra"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogr_layer_algebra/"
description: "ogr_layer_algebra – Performs various Vector layer algebraic operations"
---

<p>ogr_layer_algebra – Performs various Vector layer algebraic operations</p>
<p>Added in version 3.6.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ogr_layer_algebra [--help] [--help-general]
                    Union|Intersection|SymDifference|Identity|Update|Clip|Erase
                    -input_ds &lt;path&gt; [-input_lyr &lt;name&gt;]
                    -method_ds &lt;path&gt; [-method_lyr &lt;name&gt;]
                    -output_ds &lt;path&gt; [-output_lyr &lt;name&gt;] [-overwrite]
                    [-opt &lt;NAME&gt;=&lt;VALUE&gt;]...
                    [-f &lt;format_name&gt;] [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
                    [-input_fields {NONE|ALL|&lt;fld1&gt;,&lt;fl2&gt;,...&lt;fldN&gt;}] [-method_fields {NONE|ALL|&lt;fld1&gt;,&lt;fl2&gt;,...&lt;fldN&gt;}]
                    [-nlt &lt;geom_type&gt;] [-a_srs &lt;srs_def&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ogr_layer_algebra</b> provides a command line utility to perform various vector layer algebraic operations. The utility takes a vector input source and a method source and generates the output of the operation in the specified output file.</p>
<p><b>NOTE:</b></p> <p>ogr_layer_algebra is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vector layer-algebra</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>&lt;mode&gt;</b></dt> 
<dd>Where &lt;mode&gt; is one of the seven available modes:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Union</b></dd>
</dl> <p>A union is a set of features, which represent areas that are in either of the operand layers.</p><dl> 
<dt>•</dt> 
<dd><b>Intersection</b></dd>
</dl> <p>An intersection is a set of features, which represent the common areas of two layers.</p><dl> 
<dt>•</dt> 
<dd><b>SymDifference</b></dd>
</dl> <p>A symmetric difference is a set of features, which represent areas that are in operand layers but which do not intersect.</p><dl> 
<dt>•</dt> 
<dd><b>Identity</b></dd>
</dl> <p>The identity method identifies features in the input layer with features in the method layer possibly splitting features into several features. By default the result layer has attributes from both operand layers.</p><dl> 
<dt>•</dt> 
<dd><b>Update</b></dd>
</dl> <p>The update method creates a layer, which add features into the input layer from the method layer possibly cutting features in the input layer. By default the result layer has attributes only from the input layer.</p><dl> 
<dt>•</dt> 
<dd><b>Clip</b></dd>
</dl> <p>The clip method creates a layer, which has features from the input layer clipped to the areas of the features in the method layer. By default the result layer has attributes of the input layer.</p><dl> 
<dt>•</dt> 
<dd><b>Erase</b></dd>
</dl> <p>The erase method creates a layer, which has features from the input layer whose areas are erased by the features in the method layer. By default the result layer has attributes of the input layer.</p><dl> 
<dt><b>-input_ds &lt;path&gt;</b></dt> 
<dd>Input dataset path for the operation to be performed. For operations involving two datasets, this is one of the datasets.</dd>
</dl><dl> 
<dt><b>-input_lyr &lt;name&gt;</b></dt> 
<dd>Layer name of the <b>input_ds</b> for which the operations have to be performed ( Optional )</dd>
</dl><dl> 
<dt><b>-method_ds &lt;path&gt;</b></dt> 
<dd>Method data set path for the operation to be performed. This is usually the conditional data set supplied to the operation ( ex: clip , erase , update ) This is the Second data set in the operation ( ex : Union, Intersection , SymDifference )</dd>
</dl><dl> 
<dt><b>-method_lyr &lt;name&gt;</b></dt> 
<dd>Layer name of the <b>method_ds</b> for which the operations have to be performed ( Optional )</dd>
</dl><dl> 
<dt><b>-output_ds &lt;path&gt;</b></dt> 
<dd>Output data set path for writing the result of the operations performed by <b>ogr_layer_algebra</b>.</dd>
</dl><dl> 
<dt><b>-output_lyr_name &lt;name&gt;</b></dt> 
<dd>Layer name of the <b>output_lyr_name</b> where the output vector has to be written. ( Optional )</dd>
</dl><dl> 
<dt><b>-overwrite</b></dt> 
<dd>Indicates whether the <b>output_ds</b> have to be overwritten with the generated result of <b>ogr_layer_algebra</b>.</dd>
</dl><dl> 
<dt><b>-opt &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Attributes for which the operation has to run on <b>input_ds</b> and <b>method_ds</b>.</dd>
</dl><dl> 
<dt><b>-f &lt;format_name&gt;</b></dt> 
<dd>Select the output format.If not specified, the format is guessed from the extension (previously was ESRI Shapefile). Use the short format name</dd>
</dl><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific).</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific).</dd>
</dl><dl> 
<dt><b>-input_fields {NONE|ALL|&lt;fld1&gt;,&lt;fl2&gt;,...&lt;fldN&gt;}</b></dt> 
<dd>Comma-delimited list of fields from input layer to copy to the output layer , if eligible according to the operation.</dd>
</dl><dl> 
<dt><b>-method_fields {NONE|ALL|&lt;fld1&gt;,&lt;fl2&gt;,...&lt;fldN&gt;}</b></dt> 
<dd>Comma-delimited list of fields from method layer to copy to the output layer , if eligible according to the operation.</dd>
</dl><dl> 
<dt><b>-nlt &lt;geom_type&gt;</b></dt> 
<dd>Define the geometry type for the created layer. One of NONE, GEOMETRY, POINT, LINESTRING, POLYGON, GEOMETRYCOLLECTION, MULTIPOINT, MULTIPOLYGON, GEOMETRY25D, POINT25D, LINESTRING25D, POLYGON25D, GEOMETRYCOLLECTION25D, MULTIPOINT25D, MULTIPOLYGON25D.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Assign an output SRS, but without reprojecting <p>The coordinate reference systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
