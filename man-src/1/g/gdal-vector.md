---
title: "gdal-vector(1)"
name: "gdal-vector"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector/"
description: "gdal-vector – Entry point for vector commands"
---

<p>gdal-vector – Entry point for vector commands</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - buffer:              Compute a buffer around geometries of a vector dataset.
  - check-coverage:      Check a polygon coverage for validity
  - check-geometry:      Check a dataset for invalid geometries
  - clean-coverage:      Alter polygon boundaries to make shared edges identical, removing gaps and overlaps
  - clip:                Clip a vector dataset.
  - combine:             Combine features into collections
  - concat:              Concatenate vector datasets.
  - concave-hull:        Compute the concave hull of geometries of a vector dataset.
  - convert:             Convert a vector dataset.
  - convex-hull:         Compute the convex hull of geometries of a vector dataset.
  - create:              Create a vector dataset.
  - dissolve:            Dissolves multipart features
  - edit:                Edit metadata of a vector dataset.
  - explode-collections: Explode geometries of type collection of a vector dataset.
  - export-schema:       Export the OGR_SCHEMA from a vector dataset.
  - filter:              Filter a vector dataset.
  - grid:                Create a regular grid from scattered points.
  - index:               Create a vector index of vector datasets.
  - info:                Return information on a vector dataset.
  - layer-algebra:       Perform algebraic operation between 2 layers.
  - make-point:          Create point geometries from attribute fields
  - make-valid:          Fix validity of geometries of a vector dataset.
  - partition:           Partition a vector dataset into multiple files.
  - pipeline:            Process a vector dataset applying several steps.
  - rasterize:           Burns vector geometries into a raster.
  - rename-layer:        Rename layer(s) of a vector dataset.
  - reproject:           Reproject a vector dataset.
  - segmentize:          Segmentize geometries of a vector dataset.
  - select:              Select a subset of fields from a vector dataset.
  - set-field-type:      Modify the type of a field of a vector dataset.
  - set-geom-type:       Modify the geometry type of a vector dataset.
  - simplify:            Simplify geometries of a vector dataset.
  - simplify-coverage:   Simplify shared boundaries of a polygonal vector dataset.
  - sort:                Spatially order the features in a layer
  - sql:                 Apply SQL statement(s) to a dataset.
  - swap-xy:             Swap X and Y coordinates of geometries of a vector dataset.
  - update:              Update an existing vector dataset with an input vector dataset.
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
Options:
  --drivers               Display vector driver list as JSON document and exit</code></pre><h2>AVAILABLE SUB-COMMANDS</h2> <ul> <li><i>gdal vector clip</i></li> <li><i>gdal vector concat</i></li> <li><i>gdal vector convert</i></li> <li><i>gdal vector create</i></li> <li><i>gdal vector edit</i></li> <li><i>gdal vector filter</i></li> <li><i>gdal vector index</i></li> <li><i>gdal vector info</i></li> <li><i>gdal vector export-schema</i></li> <li><i>gdal vector layer-algebra</i></li> <li><i>gdal vector partition</i></li> <li><i>gdal vector pipeline</i></li> <li><i>gdal vector rasterize</i></li> <li><i>gdal vector rename-layer</i></li> <li><i>gdal vector reproject</i></li> <li><i>gdal vector select</i></li> <li><i>gdal vector set-field-type</i></li> <li><i>gdal vector set-geom-type</i></li> <li><i>gdal vector sql</i></li> <li><i>gdal vector update</i></li>
</ul><h2>EXAMPLES</h2> <h3>Example 1: Getting information on the file poly.gpkg (with text output)</h3> 
<pre>$ gdal vector info poly.gpkg
</pre>
<h3>Example 2: Converting file poly.gpkg to Esri File Geodatabase</h3> 
<pre>$ gdal vector convert --format=OpenFileGDB poly.gpkg poly.gdb
</pre>
<h3>Example 3: Check if the vector Parquet driver is installed</h3>
<p>Bash</p> 
<pre>gdal vector --formats | grep Parquet
</pre>
<p><br/>
PowerShell</p>
<pre>gdal vector --formats | Select-String &quot;Parquet&quot;
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
