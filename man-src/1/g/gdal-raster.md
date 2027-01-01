---
title: "gdal-raster(1)"
name: "gdal-raster"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster/"
description: "gdal-raster – Entry point for raster commands"
---

<p>gdal-raster – Entry point for raster commands</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster &lt;SUBCOMMAND&gt; [OPTIONS]
where &lt;SUBCOMMAND&gt; is one of:
  - as-features:     Create features from pixels of a raster dataset
  - aspect:          Generate an aspect map
  - blend:           Blend/compose two raster datasets
  - calc:            Perform raster algebra
  - clean-collar:    Clean the collar of a raster dataset, removing noise.
  - clip:            Clip a raster dataset.
  - color-map:       Generate a RGB or RGBA dataset from a single band, using a color map
  - compare:         Compare two raster datasets.
  - contour:         Creates a vector contour from a raster elevation model (DEM).
  - convert:         Convert a raster dataset.
  - create:          Create a new raster dataset.
  - edit:            Edit a raster dataset.
  - fill-nodata:     Fill nodata raster regions by interpolation from edges.
  - footprint:       Compute the footprint of a raster dataset.
  - hillshade:       Generate a shaded relief map
  - index:           Create a vector index of raster datasets.
  - info:            Return information on a raster dataset.
  - mosaic:          Build a mosaic, either virtual (VRT) or materialized.
  - neighbors:       Compute the value of each pixel from its neighbors (focal statistics) (alias: neighbours)
  - nodata-to-alpha: Replace nodata value(s) with an alpha band.
  - overview:        Manage overviews of a raster dataset.
  - pansharpen:      Perform a pansharpen operation.
  - pipeline:        Process a raster dataset applying several steps.
  - pixel-info:      Return information on a pixel of a raster dataset.
  - polygonize:      Create a polygon feature dataset from a raster band.
  - proximity:       Produces a raster proximity map.
  - reclassify:      Reclassify values in a raster dataset
  - reproject:       Reproject a raster dataset.
  - resize:          Resize a raster dataset without changing the georeferenced extents.
  - rgb-to-palette:  Convert a RGB image into a pseudo-color / paletted image.
  - roughness:       Generate a roughness map
  - scale:           Scale the values of the bands of a raster dataset.
  - select:          Select a subset of bands from a raster dataset.
  - set-type:        Modify the data type of bands of a raster dataset.
  - sieve:           Remove small polygons from a raster dataset.
  - slope:           Generate a slope map
  - stack:           Combine together input bands into a multi-band output, either virtual (VRT) or materialized.
  - tile:            Generate tiles in separate files from a raster dataset.
  - tpi:             Generate a Topographic Position Index (TPI) map
  - tri:             Generate a Terrain Ruggedness Index (TRI) map
  - unscale:         Convert scaled values of a raster dataset into unscaled values.
  - update:          Update the destination raster with the content of the input one.
  - viewshed:        Compute the viewshed of a raster dataset.
  - zonal-stats:     Calculate raster zonal statistics
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
Options:
  --drivers               Display raster driver list as JSON document</code></pre><h2>AVAILABLE SUB-COMMANDS</h2> <ul> <li><i>gdal raster info</i></li> <li><i>gdal raster aspect</i></li> <li><i>gdal raster blend</i></li> <li><i>gdal raster calc</i></li> <li><i>gdal raster clean-collar</i></li> <li><i>gdal raster clip</i></li> <li><i>gdal raster color-map</i></li> <li><i>gdal raster compare</i></li> <li><i>gdal raster convert</i></li> <li><i>gdal raster create</i></li> <li><i>gdal raster footprint</i></li> <li><i>gdal raster fill-nodata</i></li> <li><i>gdal raster hillshade</i></li> <li><i>gdal raster index</i></li> <li><i>gdal raster mosaic</i></li> <li><i>gdal raster neighbors</i></li> <li><i>gdal raster nodata-to-alpha</i></li> <li><i>gdal raster overview</i></li> <li><i>gdal raster pipeline</i></li> <li><i>gdal raster pixel-info</i></li> <li><i>gdal raster polygonize</i></li> <li><i>gdal raster proximity</i></li> <li><i>gdal raster reproject</i></li> <li><i>gdal raster resize</i></li> <li><i>gdal raster rgb-to-palette</i></li> <li><i>gdal raster roughness</i></li> <li><i>gdal raster scale</i></li> <li><i>gdal raster select</i></li> <li><i>gdal raster sieve</i></li> <li><i>gdal raster slope</i></li> <li><i>gdal raster stack</i></li> <li><i>gdal raster tile</i></li> <li><i>gdal raster tpi</i></li> <li><i>gdal raster tri</i></li> <li><i>gdal raster unscale</i></li> <li><i>gdal raster update</i></li> <li><i>gdal raster viewshed</i></li>
</ul><h2>EXAMPLES</h2> <h3>Example 1: Getting information on the file utm.tif (with text output)</h3> 
<pre>$ gdal raster info utm.tif
</pre>
<h3>Example 2: Converting file utm.tif to GeoPackage raster</h3> 
<pre>$ gdal raster convert utm.tif utm.gpkg
</pre>
<h3>Example 3: Getting the list of raster drivers (with JSON output)</h3> 
<pre>$ gdal raster --drivers
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
