---
title: "mincpik(1)"
name: "mincpik"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincpik/"
description: "mincpik – MNI medical image format tools"
---

<p>mincpik – MNI medical image format tools</p> <h2>DESCRIPTION</h2>
<p>Option h is ambiguous (help, horizontal) Usage:</p>
<dl> 
 
<dd>mincpik [options] &lt;infile&gt;.mnc [&lt;image.type&gt;]</dd> 
 
<dd>mincpik generates image files from MINC volumes using the Imagemagick convert utility. Use <b>-help</b> or <b>-man</b> for more information and examples</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--verbose</b></p>
<dl> 
 
<dd>Be noisy when doing things</dd>
</dl>
<p><b>--version</b></p>
<dl> 
 
<dd>Print version number and exit</dd>
</dl>
<p>-?, <b>--help</b></p>
<dl> 
 
<dd>Dump some quick help output</dd>
</dl>
<p><b>--man</b></p>
<dl> 
 
<dd>Dump a man page</dd>
</dl>
<p><b>-c</b> <b>--clobber</b></p>
<dl> 
 
<dd>overwrite the output file if it exists already</dd>
</dl>
<p><b>-f</b> <b>--fake</b></p>
<dl> 
 
<dd>do a dry run, (echo cmds only). This is usually used in combination with <b>-verbose</b> to echo commands only</dd>
</dl>
<p><b>--scale</b></p>
<dl> 
 
<dd>scaling factor for resulting image, by default images are output at twice their original resolution</dd>
</dl>
<p><b>--width</b></p>
<dl> 
 
<dd>autoscale the resulting image to have a fixed image width (in pixels)</dd>
</dl>
<p><b>--depth</b></p>
<dl> 
 
<dd>bitdepth for resulting image 8 or 16 (MSB machines only!)</dd>
</dl>
<p><b>--title</b></p>
<dl> 
 
<dd>add a title to the resulting image, if just this option is specified the text used for the title is the name of the input image file.</dd>
</dl>
<p><b>--title_text</b></p>
<dl> 
 
<dd>use the input string for the title [default: input-filename]. This option must be used in conjunction with <b>-title</b></dd>
</dl>
<p><b>--title_size</b></p>
<dl> 
 
<dd>font point size for the title</dd>
</dl>
<p><b>--anot_bar</b></p>
<dl> 
 
<dd>create an annotated bar to match the image (use height of the output image)</dd> 
 
<dd>Image range and lookup table options:</dd>
</dl>
<p><b>--range</b></p>
<dl> 
 
<dd>valid range of values for MINC file</dd>
</dl>
<p><b>--image_range</b></p>
<dl> 
 
<dd>range of image values to use for pixel intensity</dd>
</dl>
<p><b>--auto_range</b></p>
<dl> 
 
<dd>automatically determine image range using a 5 and 95% PcT. (histogram)</dd>
</dl>
<p><b>--lookup</b></p>
<dl> 
 
<dd>arguments to pass to minclookup</dd> 
 
<dd>Slicing options:</dd>
</dl>
<p><b>-s</b> <b>--slice</b></p>
<dl> 
 
<dd>slice number to get. (note this is in voxel co-ordinates)</dd>
</dl>
<p><b>-z</b> <b>--axial</b> <b>--transverse</b></p>
<dl> 
 
<dd>get an axial/transverse (z) slice</dd>
</dl>
<p><b>-y</b> <b>--coronal</b></p>
<dl> 
 
<dd>get a coronal (y) slice</dd>
</dl>
<p><b>-x</b> <b>--sagittal</b></p>
<dl> 
 
<dd>get a sagital (x) slice</dd> 
 
<dd>Triplanar options:</dd>
</dl>
<p><b>-t</b> <b>--triplanar</b></p>
<dl> 
 
<dd>create a triplanar view of the input file</dd>
</dl>
<p><b>--tilesize</b></p>
<dl> 
 
<dd>pixel size for each image in a triplanar</dd>
</dl>
<p><b>--sagittal_offset</b></p>
<dl> 
 
<dd>offset the sagittal slice from the centre</dd>
</dl>
<p><b>--sagittal_offset_perc</b></p>
<dl> 
 
<dd>offset the sagittal slice by a percentage from the centre</dd>
</dl>
<p><b>--vertical</b></p>
<dl> 
 
<dd>create a vertical triplanar view (Default)</dd>
</dl>
<p><b>--horizontal</b></p>
<dl> 
 
<dd>create a horizontal triplanar view</dd>
</dl>
