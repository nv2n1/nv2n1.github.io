---
title: "getpix(1)"
name: "getpix"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpix/"
description: "getpix – Display FITS or IRAF image values"
---

<p>getpix -Display FITS or IRAF image values</p> <h2>Synopsis</h2>
<pre><code>setpix [-vn] file.fts [x_range y_range value] [@valuefile] getpix [-vp][-n num][-g val][-l val] file.fits x_range y_range getpix [-vp][-n num][-g val][-l val] file.fits x1 y1 x2 y2 ... xn yn getpix [-vp][-n num][-g val][-l val] file.fits @file</code></pre><h2>Description</h2>
<p>Display the values of list of specified pixels or ranges of pixels in a FITS or IRAF 2-D image. Pixel values from a file of x y pairs may be displayed</p> <h2>Options</h2>
<dl> 
<dt><b>filename</b></dt> 
<dd>Name of IRAF image header file or FITS file. This must be present.</dd> 
<dt><b>@coordfile</b></dt> 
<dd>File with x y coordinates as first two tokens on lines</dd> 
<dt><b>xrange yrange</b></dt> 
<dd>Image coordinate x and y ranges as x1-x2 y1-y2 or lists of x and y coordinates, where x is the horizontal and y is along the vertical axis starting at 1,1 in the lower left corner of the image. If either range is &quot;0&quot;, all of the coordinate values along that axis are displayed.</dd> 
<dt><b>-d number</b></dt> 
<dd>Set the number of decimal places in displayed pixel values</dd> 
<dt><b>-e pixel value range</b></dt> 
<dd>Print range of pixel values in specified image region</dd> 
<dt><b>-f name</b></dt> 
<dd>Write specified region to a FITS file</dd> 
<dt><b>-g num</b></dt> 
<dd>Keep pixels with values greater than this</dd> 
<dt><b>-h</b></dt> 
<dd>Print file name on line above pixel values</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore first token per line of coordinate file</dd> 
<dt><b>-l num</b></dt> 
<dd>Keep pixels with values less than this</dd> 
<dt><b>-m</b></dt> 
<dd>Print mean of pixel values in specified image region</dd> 
<dt><b>-n num</b></dt> 
<dd>Number of pixel values printed per line</dd> 
<dt><b>-o format: Output format in C style without leading %</b></dt> 
 
<dt><b>-p</b></dt> 
<dd>Label pixel rows and columns</dd> 
<dt><b>-r num</b></dt> 
<dd>Radius (&lt;0=box) to extract in degrees/arcsec</dd> 
<dt><b>-s</b></dt> 
<dd>Print x y value with no punctuation</dd> 
<dt><b>-t</b></dt> 
<dd>Separate columns in table with tabs instead of spaces</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose header with more about the image and label pixel coordinates from input list</dd> 
<dt><b>-y</b></dt> 
<dd>Display x as rows (vertically) and y as columns (horizontally)  </dd>
</dl> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
