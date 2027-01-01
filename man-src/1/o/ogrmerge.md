---
title: "ogrmerge(1)"
name: "ogrmerge"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogrmerge/"
description: "ogrmerge – Merge several vector datasets into a single one."
---

<p>ogrmerge – Merge several vector datasets into a single one.</p> <h2>SYNOPSIS</h2>
<pre><code>ogrmerge [--help] [--help-general]
            -o &lt;out_dsname&gt; &lt;src_dsname&gt; [&lt;src_dsname&gt;]...
            [-f format] [-single] [-nln &lt;layer_name_template&gt;]
            [-update | -overwrite_ds] [-append | -overwrite_layer]
            [-src_geom_type &lt;geom_type_name&gt;[,&lt;geom_type_name&gt;]...]
            [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
            [-s_srs &lt;srs_def&gt;] [-t_srs &lt;srs_def&gt; | -a_srs &lt;srs_def&gt;]
            [-progress] [-skipfailures] [--help-general]</code></pre><p>Options specific to the -single option:</p><pre><code>[-field_strategy FirstLayer|Union|Intersection]
[-src_layer_field_name &lt;name&gt;]
[-src_layer_field_content &lt;layer_name_template&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>ogrmerge</b> takes as input several vector datasets, each of them having one or several vector layers, and copies them into a target dataset.</p>
<p>There are essentially two modes:</p> <ul> <li>the default one, where each input vector layer, is copied as a separate layer into the target dataset</li> <li>another one, activated with the -single switch, where the content of all input vector layers is appended into a single target layer. This assumes that the schema of those vector layers is more or less the same.</li>
</ul><p>Internally this generates a <i>VRT -- OGR Virtual Format</i> file, and if the output format is not VRT, final translation is done with <b>ogr2ogr</b> or <b>gdal.VectorTranslate()</b>. So, for advanced uses, output to VRT, potential manual editing of it and <b>ogr2ogr</b> can be done.</p>
<p><b>NOTE:</b></p> <p>ogrmerge is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vector concat</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-o &lt;out_dsname&gt;</b></dt> 
<dd>Output dataset name. Required.</dd>
</dl><dl> 
<dt><b>&lt;src_dsname&gt;</b></dt> 
<dd>One or several input vector datasets. Required</dd>
</dl><dl> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension (previously was ESRI Shapefile). Use the short format name</dd>
</dl><dl> 
<dt><b>-single</b></dt> 
<dd>If specified, all input vector layers will be merged into a single one.</dd>
</dl><dl> 
<dt><b>-nln &lt;layer_name_template&gt;</b></dt> 
<dd>Name of the output vector layer (in single mode, and the default is &quot;merged&quot;), or template to name the output vector layers in default mode (the default value is <b>{AUTO_NAME}</b>). The template can be a string with the following variables that will be substituted with a value computed from the input layer being processed:</dd>
</dl> <ul> <li><b>{AUTO_NAME}</b>: equivalent to <b>{DS_BASENAME}_{LAYER_NAME}</b> if both values are different, or <b>{LAYER_NAME}</b> when they are identical (case of shapefile).</li> <li><b>{DS_NAME}</b>: name of the source dataset</li> <li><b>{DS_BASENAME}</b>: base name of the source dataset</li> <li><b>{DS_INDEX}</b>: index of the source dataset</li> <li><b>{LAYER_NAME}</b>: name of the source layer</li> <li><b>{LAYER_INDEX}</b>: index of the source layer</li>
</ul>
<dl> 
<dt><b>-update</b></dt> 
<dd>Open an existing dataset in update mode.</dd>
</dl><dl> 
<dt><b>-overwrite_ds</b></dt> 
<dd>Overwrite the existing dataset if it already exists (for file based datasets)</dd>
</dl><dl> 
<dt><b>-append</b></dt> 
<dd>Open an existing dataset in update mode, and if output layers already exist, append the content of input layers to them.</dd>
</dl><dl> 
<dt><b>-overwrite_layer</b></dt> 
<dd>Open an existing dataset in update mode, and if output layers already exist, replace their content with the one of the input layer.</dd>
</dl><dl> 
<dt><b>-src_geom_type &lt;geom_type_name&gt;[,&lt;geom_type_name&gt;]...</b></dt> 
<dd>Only take into account input layers whose geometry type match the type(s) specified. Valid values for geom_type_name are GEOMETRY, POINT, LINESTRING, POLYGON, MULTIPOINT, MULTILINESTRING, MULTIPOLYGON, GEOMETRYCOLLECTION, CIRCULARSTRING, CURVEPOLYGON, MULTICURVE, MULTISURFACE, CURVE, SURFACE, TRIANGLE, POLYHEDRALSURFACE and TIN.</dd>
</dl><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific)</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific)</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Assign an output SRS</dd>
</dl><dl> 
<dt><b>-t_srs &lt;srs_def&gt;</b></dt> 
<dd>Reproject/transform to this SRS on output</dd>
</dl><dl> 
<dt><b>-s_srs &lt;srs_def&gt;</b></dt> 
<dd>Override source SRS</dd>
</dl><dl> 
<dt><b>-progress</b></dt> 
<dd>Display progress on terminal. Only works if input layers have the &quot;fast feature count&quot; capability.</dd>
</dl><dl> 
<dt><b>-skipfailures</b></dt> 
<dd>Continue after a failure, skipping the failed feature.</dd>
</dl><dl> 
<dt><b>-field_strategy FirstLayer|Union|Intersection</b></dt> 
<dd>Only used with <i>-single</i>. Determines how the schema of the target layer is built from the schemas of the input layers. May be FirstLayer to use the fields from the first layer found, Union to use a super-set of all the fields from all source layers, or Intersection to use a sub-set of all the common fields from all source layers. Defaults to Union.</dd>
</dl><dl> 
<dt><b>-src_layer_field_name &lt;name&gt;</b></dt> 
<dd>Only used with <i>-single</i>. If specified, the schema of the target layer will be extended with a new field 'name', whose content is determined by -src_layer_field_content. See <i>Example 3</i>.</dd>
</dl><dl> 
<dt><b>-src_layer_field_content &lt;layer_name_template&gt;</b></dt> 
<dd>Only used with <i>-single</i>. If specified, the schema of the target layer will be extended with a new field (whose name is given by <i>-src_layer_field_name</i>, or 'source_ds_lyr' otherwise), whose content is determined by <b>layer_name_template</b>. The syntax of <b>layer_name_template</b> is the same as for <i>-nln</i>.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Creating a VRT with a layer for each input shapefile</h3> 
<pre>ogrmerge -o merged.vrt *.shp
</pre>
<h3>Example 2: Creating a GeoPackage with a layer for each input shapefile</h3> 
<pre>ogrmerge -o merged.gpkg *.shp
</pre>
<h3>Example 3: Adding a field to indicate the source layer</h3>
<p>Concatenate the content of <b>france.shp</b> and <b>germany.shp</b> in <b>merged.shp</b>, and add a 'country' field to each feature whose value is 'france' or 'germany' depending where it comes from:</p> 
<pre>ogrmerge -single -o merged.shp france.shp germany.shp -src_layer_field_name country
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
