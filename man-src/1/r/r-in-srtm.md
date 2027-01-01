---
title: "r.in.srtm(1)"
name: "r-in-srtm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-srtm/"
description: "r.in.srtm – Imports SRTM HGT files into raster map."
---

<p><i></i><b>r.in.srtm</b> - Imports SRTM HGT files into raster map.</p> <h2>KEYWORDS</h2>
<p>raster, import, SRTM</p> <h2>SYNOPSIS</h2>
<p>r.in.srtm r.in.srtm --help r.in.srtm [-1] input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-1</b></dt> 
<dd>Input is a 1-arcsec tile (default: 3-arcsec)</dd> 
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
<dd>Name of SRTM input tile (file without .hgt.zip extension)</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map (default: input tile)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.srtm</i> imports SRTM HGT files into GRASS. SRTM Version 1 and improved Version 2 data sets can be downloaded from NASA at this site: <br/> http://dds.cr.usgs.gov/srtm/ (archived) <br/> https://earthexplorer.usgs.gov/</p>
<p>Gap-filled SRTM Version 3 data can be downloaded from USGS at this site: <br/> https://e4ftl01.cr.usgs.gov/MEASURES/SRTMGL3.003/2000.02.11/</p> <h2>NOTES</h2>
<p>SRTM tiles are of 1 degree by 1 degree size. The SRTM filename contains the coordinates which refer to the <b>center</b> of the lower left pixel (e.g., N51E010: lower left cell center at 10E, 51N). To identify a tile name, a grid can be easily visualized by <i>d.grid</i>: <br/>
</p>
<pre>d.grid size=1
</pre>
<p>To import TOPEX/SRTM30 PLUS data, use <i>r.in.bin</i>.</p> <h2>REFERENCES</h2>
<p>M. Neteler, 2005. SRTM and VMAP0 data in OGR and GRASS. <i>GRASS Newsletter</i>, Vol.3, pp. 2-6, June 2005. ISSN 1614-8746.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.bin,</i> <i>r.in.srtm.region (Addon),</i> <i>r.in.nasadem (Addon)</i> <i></i></p>
<p>The Shuttle Radar Topography Mission homepage at NASA’s JPL. (archived) <br/> The SRTM Web Forum (archived)</p> <h2>AUTHORS</h2>
<p>Markus Neteler <br/> Improved by W. Kyngesburye and H. Bowman <br/> Update for SRTM V3 by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.srtm source code (history)</p>
<p>Latest change: Tuesday Nov 11 15:17:03 2025 in commit: 59f1608a354cb5e6c1a7a5cc477633b8632d1774</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
