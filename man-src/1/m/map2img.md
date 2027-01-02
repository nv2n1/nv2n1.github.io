---
title: "map2img(1)"
name: "map2img"
section: "1"
letter: "m"
url: "/docs/linux/man/1-map2img/"
description: "map2img – create a map image from a mapfile"
---

<p>map2img – create a map image from a mapfile</p> <h2>SYNOPSIS</h2>
<pre><code>map2img
-m mapfile [-o image] [-e minx miny maxx maxy] [-s sizex sizey] [-l " layer1 [layer2...]"] [-i format] [-all_debug n] [-map_debug n] [-layer_debug layername n] [-p n] [-c n] [-d layername datavalue]</code></pre><h2>DESCRIPTION</h2>
<p><b>map2img</b> creates a map image from a mapfile. Output is either PNG or GIF depending on what version of the GD library is used. This is a useful utility to test your mapfile. You can simply provide the path to your mapfile and the name of an output image, and an image should be returned. If an image cannot be created an error will be displayed at the command line that should refer to a line number in the mapfile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> <i>mapfile</i></dt> 
<dd>Map file to operate on - required</dd> 
<dt><b>-i</b> <i>format</i></dt> 
<dd>Override the IMAGETYPE value to pick output format</dd> 
<dt><b>-o</b> <i>image</i></dt> 
<dd>Output filename (STDOUT if not provided)</dd> 
<dt><b>-e</b> <i>minx</i> <i>miny</i> <i>maxx</i> <i>maxy</i></dt> 
<dd>Extents to render</dd> 
<dt><b>-s</b> <i>sizex</i> <i>sizey</i></dt> 
<dd>Output image size</dd> 
<dt><b>-l</b> <i>layers</i></dt> 
<dd>Layers to enable - make sure they are quoted and space separated if more than one listed</dd> 
<dt><b>-all_debug</b> <i>n</i></dt> 
<dd>Set debug level for map and all layers</dd> 
<dt><b>-map_debug</b> <i>n</i></dt> 
<dd>Set map debug level</dd> 
<dt><b>-layer_debug</b> <i>layername</i> <i>n</i></dt> 
<dd>Set layer debug level</dd> 
<dt><b>-c</b> <i>n</i></dt> 
<dd>Draw map <i>n</i> number of times</dd> 
<dt><b>-p</b> <i>n</i></dt> 
<dd>Pause for <i>n</i> seconds after reading the map</dd> 
<dt><b>-d</b> <i>layername</i> <i>datavalue</i></dt> 
<dd>Change DATA value for layer</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>Example #1</b></p>

<pre>map2img -m vector_blank.map -o test.png
      </pre>
<p>Result:</p>
<p>A file named 'test.png' is created, that you can drag into your browser to view.</p>
<p><b>Example #2</b></p>

<pre>map2img -m gmap75.map -o test2.png -map_debug 3
      </pre>
<p>Result:</p>
<p>A file named 'test2.png' is created, and layer draw speeds are returned such as:</p>

<pre>msDrawRasterLayerLow(bathymetry): entering
msDrawMap(): Layer 0 (bathymetry), 0.601s
msDrawMap(): Layer 3 (drain_fn), 0.200s
msDrawMap(): Layer 4 (drainage), 0.300s
msDrawMap(): Layer 5 (prov_bound), 0.191s
msDrawMap(): Layer 6 (fedlimit), 0.030s
msDrawMap(): Layer 9 (popplace), 0.080s
msDrawMap(): Drawing Label Cache, 0.300s
msDrawMap() total time: 1.702s
msSaveImage() total time: 0.040s
      </pre>
<p><b>Example #3</b></p>

<pre>map2img -m gmap75.map -o test3.png -all_debug 3
      </pre>
<p>Result:</p>
<p>A file named 'test3.png' is created, layer draw speeds are returned, and some warnings that index qix files are not found, such as:</p>

<pre>msLoadMap(): 0.671s
msDrawRasterLayerLow(bathymetry): entering.
msDrawGDAL(): src=72,417,3077,2308, dst=0,0,400,300
msDrawGDAL(): red,green,blue,alpha bands = 1,0,0,0
msDrawMap(): Layer 0 (bathymetry), 0.090s
msSearchDiskTree(): Search returned no results. Unable to open spatial index
for D:\ms4w\apps\gmap\htdocs/.\../data/drain_fn.qix. In most cases you can
safely ignore this message, otherwise check file names and permissions.
msDrawMap(): Layer 3 (drain_fn), 0.010s
msDrawMap(): Layer 4 (drainage), 0.050s
msSearchDiskTree(): Search returned no results. Unable to open spatial index
for D:\ms4w\apps\gmap\htdocs/.\../data/province.qix. In most cases you can
safely ignore this message, otherwise check file names and permissions.
msDrawMap(): Layer 5 (prov_bound), 0.030s
msSearchDiskTree(): Search returned no results. Unable to open spatial index
for D:\ms4w\apps\gmap\htdocs/.\../data/fedlimit.qix. In most cases you can
safely ignore this message, otherwise check file names and permissions.
msDrawMap(): Layer 6 (fedlimit), 0.010s
msDrawMap(): Layer 9 (popplace), 0.010s
msDrawMap(): Drawing Label Cache, 0.201s
msDrawMap() total time: 0.401s
msSaveImage() total time: 0.010s
map2img total time: 1.082s
      </pre>
