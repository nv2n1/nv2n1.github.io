---
title: "rl2tool(1)"
name: "rl2tool"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rl2tool/"
description: "rl2tool – CLI tool for RasterLite2"
---

<p>rl2tool – CLI tool for RasterLite2</p> <h2>SYNOPSIS</h2>
<pre><code>rl2tool
mode [ARGLIST]</code></pre><h2>DESCRIPTION</h2>
<p><b>rl2tool</b> is a CLI tool for RasterLite2.</p> <h2>OPTIONS</h2>
<p>Mode: CREATE</p>
<p>will create a new RasterLite2 Raster Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-smp</b> <i>keyword</i>, <b>--sample-type</b> <i>keyword</i></dt> 
<dd>Sample Type keyword (see list)</dd> 
<dt><b>-pxl</b> <i>keyword</i>, <b>--pixel-type</b> <i>keyword</i></dt> 
<dd>Pixel Type keyword (see list)</dd> 
<dt><b>-bds</b> <i>integer</i>, <b>--num-bands</b> <i>integer</i></dt> 
<dd>Number of Bands</dd> 
<dt><b>-cpr</b> <i>keyword</i>, <b>--compression</b> <i>keyword</i></dt> 
<dd>Compression keyword (see list)</dd> 
<dt><b>-qty</b> <i>integer</i>, <b>--quality</b> <i>integer</i></dt> 
<dd>Compression Quality [0-100]</dd> 
<dt><b>-tlw</b> <i>integer</i>, <b>--tile-width</b> <i>integer</i></dt> 
<dd>Tile Width [pixels]</dd> 
<dt><b>-tlh</b> <i>integer</i>, <b>--tile-height</b> <i>integer</i></dt> 
<dd>Tile Height [pixels]</dd> 
<dt><b>-srid</b> <i>integer</i>, <b>--srid</b> <i>integer</i></dt> 
<dd>SRID value</dd> 
<dt><b>-nosrid</b>, <b>--no-srid</b></dt> 
<dd>No SRID</dd> 
<dt><b>-res</b> <i>number</i>, <b>--resolution</b> <i>number</i></dt> 
<dd>pixel resolution(X and Y)</dd> 
<dt><b>-xres</b> <i>number</i>, <b>--x-resol</b> <i>number</i></dt> 
<dd>pixel resolution(X specific)</dd> 
<dt><b>-yres</b> <i>number</i>, <b>--y-resol</b> <i>number</i></dt> 
<dd>pixel resolution(Y specific)</dd> 
<dt><b>-nd</b> <i>pixel</i>, <b>--no-data</b> <i>pixel</i></dt> 
<dd>NO-DATA pixel value</dd>
</dl>
<p>SampleType Keywords:</p>
<p>1-BIT 2-BIT 4-BIT INT8 UINT8 INT16 UINT16 INT32 UINT32 FLOAT DOUBLE</p>
<p>PixelType Keywords:</p>
<p>MONOCHROME PALETTE GRAYSCALE RGB MULTIBAND DATAGRID</p>
<p>Compression Keywords:</p>
<p>NONE DEFLATE LZMA GIF PNG JPEG WEBP LL_WEBP FAX3 FAX4</p>
<p>Mode: DROP</p>
<p>will drop an existing RasterLite2 Raster Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd>
</dl>
<p>Mode: IMPORT</p>
<p>will create a new Raster Section by importing an external image or raster file</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-src</b> <i>pathname</i>, <b>--src-path</b> <i>pathname</i></dt> 
<dd>input Image/Raster path</dd> 
<dt><b>-dir</b> <i>pathname</i>, <b>--dir-path</b> <i>pathname</i></dt> 
<dd>input directory path</dd> 
<dt><b>-ext</b> <i>string</i>, <b>--file-ext</b> <i>string</i></dt> 
<dd>extension file extension (e.g. .tif)</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-srid</b> <i>integer</i>, <b>--srid</b> <i>integer</i></dt> 
<dd>optional: force SRID value</dd> 
<dt><b>-wf</b>&gt;, <b>--worldfile</b></dt> 
<dd>requires a Worldfile</dd> 
<dt><b>-pyr</b>, <b>--pyramidize</b></dt> 
<dd>immediately build Pyramid levels</dd>
</dl>
<p>Mode: EXPORT</p>
<p>will export an external image from a Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-dst</b> <i>pathname</i>, <b>--dst-path</b> <i>pathname</i></dt> 
<dd>output Image/Raster path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-res</b> <i>number</i>, <b>--resolution</b> <i>number</i></dt> 
<dd>pixel resolution (X and Y)</dd> 
<dt><b>-xres</b> <i>number</i>, <b>--x-resol</b> <i>number</i></dt> 
<dd>pixel resolution (X specific)</dd> 
<dt><b>-yres</b> <i>number</i>, <b>--y-resol</b> <i>number</i></dt> 
<dd>pixel resolution (Y specific)</dd> 
<dt><b>-minx</b> <i>number</i>, <b>--min-x</b> <i>number</i></dt> 
<dd>X coordinate (lower-left corner)</dd> 
<dt><b>-miny</b> <i>number</i>, <b>--min-y</b> <i>number</i></dt> 
<dd>Y coordinate (lower-left corner)</dd> 
<dt><b>-maxx</b> <i>number</i>, <b>--max-x</b> <i>number</i></dt> 
<dd>X coordinate (upper-right corner)</dd> 
<dt><b>-maxy</b> <i>number</i>, <b>--max-y</b> <i>number</i></dt> 
<dd>Y coordinate (upper-left corner)</dd> 
<dt><b>-cx</b> <i>number</i>, <b>--center-x</b> <i>number</i></dt> 
<dd>X coordinate (center)</dd> 
<dt><b>-cy</b> <i>number</i>, <b>--center-y</b> <i>number</i></dt> 
<dd>Y coordinate (center)</dd> 
<dt><b>-outw</b> <i>number</i>, <b>--out-width</b> <i>number</i></dt> 
<dd>image width (in pixels)</dd> 
<dt><b>-outh</b> <i>number</i>, <b>--out-height</b> <i>number</i></dt> 
<dd>image height (in pixels)</dd>
</dl>
<p>In order to export a raster you are expected to specify:</p>
<dl> 
<dt>- the intended resolution (<b>-res</b> OR <b>-xres</b> AND <b>-yres</b>)</dt> 
 
<dt>- the output image size (<b>-outw</b> AND <b>-outh</b>)</dt> 
 
<dt>- a single tie-point, defined as one of:</dt> 

</dl> <dl> 
<dt>- Output Image Center point: <b>-cx</b> AND <b>-cy</b></dt> 
 
<dt>- Output Image LowerLeft corner: <b>-minx</b> AND <b>-miny</b></dt> 
 
<dt>- Output Image LowerRight corner: <b>-maxx</b> AND <b>-miny</b></dt> 
 
<dt>- Output Image UpperLeft corner: <b>-minx</b> AND <b>-maxy</b></dt> 
 
<dt>- Output Image UpperRight corner: <b>-maxx</b> AND <b>-maxy</b></dt> 

</dl> <p>Mode: DELETE</p>
<p>will delete a Raster Section</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-sec</b> <i>string</i>, <b>--section</b> <i>string</i></dt> 
<dd>Section's name</dd>
</dl>
<p>Mode: PYRAMIDIZE</p>
<p>will (re)build all Pyramid levels supporting a Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-sec</b> <i>string</i>, <b>--section</b> <i>string</i></dt> 
<dd>optional: Section's name <p>default is &quot;All Sections&quot;</p> </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>optional: rebuilds from scratch</dd>
</dl>
<p>Mode: PYRAMIDIZE-MONOLITHIC</p>
<p>will (re)build all Pyramid levels (Monolithic) supporting a Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-lev</b> <i>number</i>, <b>--virt-levels</b> <i>number</i></dt> 
<dd>number of virt-levels <p>could be one of: 1, 2 or 3</p> </dd>
</dl>
<p>Mode: DE-PYRAMIDIZE</p>
<p>will delete Pyramid levels</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-sec</b> <i>string</i>, <b>--section</b> <i>string</i></dt> 
<dd>optional: Section's name <p>default is &quot;All Sections&quot;</p> </dd>
</dl>
<p>Mode: LIST</p>
<p>will list Raster Sections within a Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-sec</b> <i>string</i>, <b>--section</b> <i>string</i></dt> 
<dd>optional: Section's name <p>default is &quot;All Sections&quot;</p> </dd>
</dl>
<p>Mode: MAP</p>
<p>will output a PNG Map representing all Raster Sections within a Coverage</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-dst</b> <i>pathname</i>, <b>--dst-path</b> <i>pathname</i></dt> 
<dd>output Image/Raster path</dd> 
<dt><b>-outw</b> <i>number</i>, <b>--out-width</b> <i>number</i></dt> 
<dd>image width (in pixels)</dd> 
<dt><b>-outh</b> <i>number</i>, <b>--out-height</b> <i>number</i></dt> 
<dd>image height (in pixels)</dd>
</dl>
<p>Mode: CATALOG</p>
<p>will list all Coverages from within a RasterLite2 DB</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd>
</dl>
<p>Mode: HISTOGRAM</p>
<p>will create a PNG showing a band Histogram</p>
<dl> 
<dt><b>-db</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>RasterLite2 DB path</dd> 
<dt><b>-cov</b> <i>string</i>, <b>--coverage</b> <i>string</i></dt> 
<dd>Coverage's name</dd> 
<dt><b>-sec</b> <i>string</i>, <b>--section</b> <i>string</i></dt> 
<dd>optional: Section's name <p>default is &quot;All Sections&quot;</p> </dd> 
<dt><b>-bnd</b> <i>integer</i>, <b>--band-index</b> <i>integer</i></dt> 
<dd>a valid band index <p>default is band index 0</p> </dd> 
<dt><b>-dst</b> <i>pathname</i>, <b>--dst-path</b> <i>pathname</i></dt> 
<dd>output PNG path <p>default is <i>./hist_cov_sec_idx.png</i></p> </dd>
</dl>
<p>optional DB specific settings:</p>
<dl> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe [but faster] mode</dd>
</dl>
