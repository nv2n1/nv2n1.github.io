---
title: "img-raw(3)"
name: "img-raw"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-raw/"
description: "img-raw – Raw data format (raw)"
---

<p>img-raw – Raw data format (raw)</p> <h2>SYNOPSIS</h2>
<p>package require img::raw ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::raw</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Raw data format (raw). More specifically <b>img::raw</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>raw</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in raw format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>raw</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::raw</b> is <i>not</i> loaded when doing a <b>package require Img</b>, but must be loaded explicitly via <b>package require img::raw</b>.</p> <h2>SUPPORTED TYPES</h2>
<p>This format handler supports the following image types for reading:</p>
<p>Grayscale (1 channel), Grayscale-Alpha (2 channels), Truecolor (3 channels) and Truecolor-Alpha (4 channels) images using the following data types</p>
<ul> <li>64-bit floating point values</li> <li>32-bit floating point values</li> <li>32-bit unsigned integer values</li> <li>16-bit unsigned integer values</li> <li>8-bit unsigned integer values</li>
</ul>
<p>This format handler supports the following image types for writing:</p>
<p>Truecolor (3 channels) and Truecolor-Alpha (4 channels) images using 8-bit integer values.</p>
<p>There are two supported file format versions:</p>
<p>One containing the raw binary data only, the other with a 7 line ASCII header of the following form:</p> <pre>     Magic=RAW          File format identifier. Fixed value.
     Width=128          Image width in pixels.
     Height=128         Image height in pixels.
     NumChan=1          Possible values: 1, 2, 3 or 4.
     ByteOrder=Intel    Possible values: &quot;Intel&quot; or &quot;Motorola&quot;.
     ScanOrder=TopDown  Possible values: &quot;TopDown&quot; or &quot;BottomUp&quot;.
     PixelType=byte     Possible values: &quot;double&quot;, &quot;float&quot;, &quot;int&quot;, &quot;short&quot; or &quot;byte&quot;.
</pre><p>For a more detailed description of the file format versions and functions to read the data with Matlab or GNU Octave, see the <i>PAWT File Format Documentation</i> [https://www.tcl3d.org/pawt/download/PawtFileFormats.pdf].</p><h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.4.0. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-useheader</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.4.0. <p>If set to <b>true</b>, use the file header information for reading and writing. Default is <b>true</b>.</p> </dd> 
<dt><b>-width</b> <i>int</i></dt> 
<dd>This option is supported for reading image data without header only. Available since version 1.4.0. <p>Specify the width of the input image. Default is <b>128</b>.</p> </dd> 
<dt><b>-height</b> <i>int</i></dt> 
<dd>This option is supported for reading image data without header only. Available since version 1.4.0. <p>Specify the height of the input image. Default is <b>128</b>.</p> </dd> 
<dt><b>-nchan</b> <i>int</i></dt> 
<dd>This option is supported for reading image data without header. Available since version 1.4.0. <p>Specify the number of channels of the input image. Default is <b>1</b>.</p> </dd> 
<dt><b>-numchan</b> <i>int</i></dt> 
<dd>This option is supported for reading image data without header. Available since version 2.1.0. <p>Specify the number of channels of the input image. Default is <b>1</b>.</p> </dd> 
<dt><b>-withalpha</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 2.1.0. <p>If set to <b>false</b>, an alpha channel is ignored during reading or writing. Default is <b>true</b>.</p> </dd> 
<dt><b>-byteorder</b> <i>string</i></dt> 
<dd>This option is supported for reading image data without header only. Available since version 1.4.0. <p>Specify the byteorder of the input image data. Possible values: <b>Intel</b> or <b>Motorola</b>. Default is assuming the same byteorder as that of the host computer.</p> </dd> 
<dt><b>-scanorder</b> <i>string</i></dt> 
<dd>This option is supported for reading and writing image data without header. Available since version 1.4.0. <p>Specify the scanline order of the input image. Possible values: <b>TopDown</b> or <b>BottomUp</b>. Default is <b>TopDown</b>.</p> </dd> 
<dt><b>-pixeltype</b> <i>string</i></dt> 
<dd>This option is supported for reading image data without header only. Available since version 1.4.0. <p>Specify the type of the pixel values. Possible values: <b>double</b>, <b>float</b>, <b>int</b>, <b>short</b> or <b>byte</b>. Default is <b>byte</b>.</p> <p>RAW files are always written in <b>byte</b> pixel format.</p> </dd> 
<dt><b>-skipbytes</b> <i>int</i></dt> 
<dd>This option is supported for reading image data without header only. Available since version 1.4.14. <p>Specify the number of bytes to skip before reading image data. Default is <b>0</b>.</p> </dd> 
<dt><b>-map</b> <i>string</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.7. <p>Specify the mode when mapping the 16, 32 or 64-bit values to 8-bit grayscale values for displaying. Possible values: <b>none</b>, <b>minmax</b>, <b>agc</b>. Default mode is <b>minmax</b>.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>If mode is set to <b>none</b>, no mapping of input values is done. Use this mode, if the input values are already in the range of 0 ..255. When using mode <b>none</b>, no information about the minimum and maximum input values is gathered during reading and therefore no verbose output is printed. On the other hand reading the input data is faster.</dd> 
<dt>[2]</dt> 
<dd>Mode <b>minmax</b> maps the minimum and maximum input data to 256 grayscale values.</dd> 
<dt>[3]</dt> 
<dd>Mode <b>agc</b> applies an automatic gain control algorithmn to the input values. Currently implemented for 1-channel 32-bit float images only.</dd>
</dl> <dl> 
<dt><b>-min</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify the minimum pixel value to be used for mapping the input data to 8-bit image values. If not specified or negative, the minimum value found in the image data. Valid for mapping mode: <b>minmax</b>.</p> </dd> 
<dt><b>-max</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify the maximum pixel value to be used for mapping the input data to 8-bit image values. If not specified or negative, the maximum value found in the image data. Valid for mapping mode: <b>minmax</b>.</p> </dd> 
<dt><b>-gamma</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify a gamma correction to be applied when mapping the input data to 8-bit image values. Default is <b>1.0</b>. Valid for mapping modes: <b>minmax</b> and <b>agc</b>.</p> </dd> 
<dt><b>-saturation</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.7. <p>The supplied value specifies the saturation value, i.e. all input values greater than the saturation value are mapped to white. If not specified or negative, do not use saturation. Valid for mapping mode: <b>agc</b>.</p> </dd> 
<dt><b>-cutoff</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.7. <p>The supplied value specifies the cut-off value in percent. The cut-off value specifies, how many pixels from the lower and upper part of the histogram are not considered for mapping. This option is useful, if there are some hot or cold spots in the image. Default is <b>3.0</b>. Valid for mapping mode: <b>agc</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
