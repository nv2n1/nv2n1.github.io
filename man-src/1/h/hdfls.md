---
title: "hdfls(1)"
name: "hdfls"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdfls/"
description: "hdfls – list basic information about an HDF file"
---

<p>hdfls – list basic information about an HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdfls [-o] [-l] [-d] [-v] [-g] [-s] [-h] [-t n] hdf_file</code></pre><h2>DESCRIPTION</h2>
<p><b>hdfls</b> provides general information about the tags, reference numbers, and if requested, lengths of the data elements.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>display the reference numbers in ascending order.</dd> 
<dt><b>-l</b></dt> 
<dd>long format. Display more information about the file.</dd> 
<dt><b>-d</b></dt> 
<dd>Display offset and length information for each element in the file.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose. Display annotation and label text, along with the format triggered by the -l flag.</dd> 
<dt><b>-g</b></dt> 
<dd>Group. List items by group.</dd> 
<dt><b>-s</b></dt> 
<dd>Special elements. Display detailed information about special elements.</dd> 
<dt><b>-d</b></dt> 
<dd>Display offset and length information for each element in the file.</dd> 
<dt><b>-h</b></dt> 
<dd>Dump DD block information.</dd> 
<dt><b>-t</b><i> n</i></dt> 
<dd>Tag. Only list information about the specified tag. Must be followed by a tag number.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A file called &quot;aa.hdf&quot; contains three items associated with a raster image; the image dimensions, a palette, and the raster image. To display information about the contents of this file, the following command is used.</p>
<p>hdfls aa.hdf</p>
<p>The following output is displayed:</p>
<pre>        aa.hdf:
Image Dimensions-8:                     (Raster-8): (tag 200)
        Ref nos: 1
Image Palette-8:                        (Raster-8): (tag 201)
        Ref nos: 3
Raster Image-8:                 (Raster-8): (tag 202)
        Ref nos: 1
</pre><p>The following displays the same information with the length of each data element:</p><p>hdfls -l aa.hdf</p>
<p>This would result in the following information being displayed:</p>
<pre>        aa.hdf:
        Image Dimensions-8:             (Raster-8)      : (tag 200)
        Ref no 1                4 bytes
        Image Palette-8:                (Raster-8)      : (tag 201)
        Ref no 3                768 bytes
        Raster Image-8:         (Raster-8)      : (tag 202)
        Ref no 1                120000 bytes</pre> <h2>SEE ALSO</h2>
<p><b>hdf</b>(5)</p>
