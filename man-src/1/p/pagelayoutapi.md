---
title: "pagelayoutapi(1)"
name: "pagelayoutapi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pagelayoutapi/"
description: "pagelayoutapi – API for the pagelayout LaTeX class"
---

<p><b>pagelayoutapi</b> - API for the pagelayout LaTeX class</p> <h2>SYNOPSIS</h2>
<p>pagelayoutapi getwidth % FILE</p><p>pagelayoutapi getheight % FILE</p><p>pagelayoutapi optimize % FILE % FILENAME % EXTENSION % ORIGINALWIDTH % ORIGINALHEIGHT % CROPLEFT % CROPRIGHT % CROPTOP % CROPBOTTOM % DENSITY % WIDTH % HEIGHT % DOWNSAMPLETHRESHOLD % UNSHARP % QUALITY</p><p>pagelayoutapi makeshadow % FILENAME % STANDARDDEVIATION % OPACITY % COLOR % WIDTH % HEIGHT % FRAMEWIDTH % FRAMEHEIGHT % MARGIN % BORDERRADIUS</p><p>pagelayoutapi start [% import % [GRAPHICSPATH]] [% turbo % JOBNAME]</p><p>pagelayoutapi batchoptimize % BATCHLIST</p><h2>DESCRIPTION</h2>
<p>This script provides an API for the pagelayout LaTeX class.</p>
<dl> 
<dt><b>pagelayoutapi getwidth</b></dt> 
<dd>Returns the width in pixels for the given image file.</dd> 
<dt><b>pagelayoutapi getheight</b></dt> 
<dd>Returns the height in pixels for the given image file.</dd> 
<dt><b>pagelayoutapi optimize</b></dt> 
<dd>Creates a cropped, rezised, sharpend and compressed image and stores it in the cache directory.</dd> 
<dt><b>pagelayoutapi makeshadow</b></dt> 
<dd>Creates a shadow image and stores it in the cache directory.</dd> 
<dt><b>pagelayoutapi start</b></dt> 
<dd>The import parameter triggers the image import (see pagelayout-manual.pdf chapter &quot;Image Optimization&quot;). Running the command with the parameter turbo, where the jobname is the filename of the document, processes the document in a special batch mode, that creates a batch list and calls the command <b>pagelayoutapi batchoptimize</b>.</dd> 
<dt><b>pagelayoutapi batchoptimize</b></dt> 
<dd>Optimizes multiple images in parallel.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints a help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information.</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt>FILE</dt> 
<dd>filename with extension (eg. IMG1234.JPEG)</dd> 
<dt>FILENAME</dt> 
<dd>filename without extension (eg. IMG1234)</dd> 
<dt>EXTENSION</dt> 
<dd>optimized file extension (.jpg|.png)</dd> 
<dt>DENSITY</dt> 
<dd>density in ppi (eg. 72)</dd> 
<dt>DOWNSAMPLETHRESHOLD</dt> 
<dd>downsample threshold (integer &gt;= 100)</dd> 
<dt>UNSHARP</dt> 
<dd>unsharp filter (eg. 2x1)</dd> 
<dt>QUALITY</dt> 
<dd>quality (integer &gt; 0, &lt;= 100)</dd> 
<dt>STANDARDDEVIATION</dt> 
<dd>standard deviation (decimal &gt; 0.0)</dd> 
<dt>OPACITY</dt> 
<dd>opacity (decimal &gt;= 0.0, &lt;= 1.0)</dd> 
<dt>COLOR</dt> 
<dd>color string (eg. pink)</dd> 
<dt>GRAPHICSPATH</dt> 
<dd>list of directories (eg. {images/}{tmp/})</dd> 
<dt>JOBNAME</dt> 
<dd>LaTeX filename without extension (eg. my-document)</dd> 
<dt>BATCHLIST</dt> 
<dd>a flat list of batch items where each batch item is a flat list of the 15 parameters required by the command `pagelayoutapi optimize`</dd>
</dl>
<p>All other parameters are length dimensions. The command <b>pagelayoutapi optimize</b> expects integer values in the LaTeX unit sp (eg. 65536). The command <b>pagelayoutapi makeshadow</b> expects decimal values in a SVG compatible unit (eg. 420.0pt).</p> <h2>ENVIRONMENT</h2>
<p><b>pagelayoutapi</b> requires ImageMagick 7.0 or later and Inkscape 1.0 or later.</p>
<dl> 
<dt><b>PAGELAYOUT_IMPORT_DIRECTORY</b></dt> 
<dd>Defines a system wide import directory.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>pagelayoutapi</b> was written by Friedemann Bartels. <i>https://github.com/friedemannbartels</i></p> <h2>LICENSE</h2>
<p>Copyright (c) 2022-2023 Friedemann Bartels. Free use of this software is granted under the terms of the LaTeX Project Public License version 1.3c or later.</p>
