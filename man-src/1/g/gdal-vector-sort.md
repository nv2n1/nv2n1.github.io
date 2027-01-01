---
title: "gdal-vector-sort(1)"
name: "gdal-vector-sort"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-sort/"
description: "gdal-vector-sort – Spatially sort a vector dataset"
---

<p>gdal-vector-sort – Spatially sort a vector dataset</p>
<p>Added in version 3.13.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector sort [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Spatially order the features in a layer
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name(s) [may be repeated] [not available in pipelines]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
                                                       Mutually exclusive with --upsert
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name [not available in pipelines]
  --skip-errors                                        Skip errors when writing features [not available in pipelines]
  --geometry-field &lt;GEOMETRY-FIELD&gt;                    Name of geometry field to use in sort
  --method &lt;METHOD&gt;                                    Geometry sorting algorithm. METHOD=hilbert|strtree (default: hilbert)
  --use-tempfile                                       Write features to a temporary file to avoid reading the entire input dataset into memory
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector sort</b> sorts the features in a vector dataset according to the position of its geometries. The sorting method can be specified via <i>--method</i>, with Hilbert and Sort-Tile-Recursive (STRTree) algorithms available.</p>
<p>Features that have null or empty geometries will be placed at the end of the sorted dataset.</p>
<p>This command can also be used as a step of <i>gdal vector pipeline</i>.</p>
<p><b>NOTE:</b></p> <p>Use of the STRtree algorithm requires a GDAL build against the GEOS library.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--geometry-field &lt;GEOMETRY-FIELD&gt;</b></dt> 
<dd>The name of the geometry field by which features should be sorted.</dd>
</dl><dl> 
<dt><b>--method &lt;METHOD&gt;</b></dt> 
<dd>Specifies the sorting method. Available options are:</dd>
</dl> <ul> <li>hilbert : default method. Geometries are sorted according to the Hilbert code of the center point of their bounding box</li> <li>strtree : Geometries are sorted by constructing a sort-tile-recursive tree using the GEOS library and performing a depth-first iteration.</li>
</ul>
<dl> 
<dt><b>--use-tempfile</b></dt> 
<dd>Write the input features to a temporary file from which they can be read in sorted order. Avoids the need to load the entire input layer into memory.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create a cloud-optimized Shapefile</h3> 
<pre>$ gdal vector sort in.gpkg out.shp --method hilbert --lco SPATIAL_INDEX=YES
</pre>
<h2>AUTHOR</h2>
<p>Dan Baston &lt;dbaston@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
