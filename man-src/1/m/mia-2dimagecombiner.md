---
title: "mia-2dimagecombiner(1)"
name: "mia-2dimagecombiner"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dimagecombiner/"
description: "mia-2dimagecombiner – Combine two 2D images."
---

<p>mia-2dimagecombiner – Combine two 2D images.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dimagecombiner -1 &lt;in-file-1&gt; -2 &lt;in-file-2&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dimagecombiner</b> Combine two image by a given operation.</p> <h2>OPTIONS</h2> <dl> 
<dt>-1 --in-file-1=(input, required); io</dt> 
<dd>first input image to be combined <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-2 --in-file-2=(input, required); io</dt> 
<dd>second input image to be combined <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output image(s) that have been filtered <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-p --operation=absdiff</dt> 
<dd>operation to be applied <br/> For supported plugins see PLUGINS:2dimage/combiner</dd>
</dl> <h3>Help &amp; Info</h3> <dl> 
<dt>-V --verbose=warning</dt> 
<dd>verbosity of output, print messages of given level and higher priorities. Supported priorities starting at lowest level are:  </dd>
</dl>
<p><i>trace</i> ‐ Function call trace</p>
<p><i>debug</i> ‐ Debug output</p>
<p><i>info</i> ‐ Low level messages</p>
<p><i>message</i> ‐ Normal messages</p>
<p><i>warning</i> ‐ Warnings</p>
<p><i>fail</i> ‐ Report test failures</p>
<p><i>error</i> ‐ Report errors</p>
<p><i>fatal</i> ‐ Report only fatal errors</p>
<dl> 
<dt> --copyright</dt> 
<dd>print copyright information  </dd> 
<dt>-h --help</dt> 
<dd>print this help  </dd> 
<dt>-? --usage</dt> 
<dd>print a short help  </dd> 
<dt> --version</dt> 
<dd>print the version number and exit  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>PLUGINS: 2dimage/combiner</h2>
<dl> 
<dt><b>absdiff</b></dt> 
<dd>Image combiner 'absdiff'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>add</b></dt> 
<dd>Image combiner 'add'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>div</b></dt> 
<dd>Image combiner 'div'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>mul</b></dt> 
<dd>Image combiner 'mul'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>sub</b></dt> 
<dd>Image combiner 'sub'</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: 2dimage/io</h2>
<dl> 
<dt><b>bmp</b></dt> 
<dd>BMP 2D-image input/output support. The plug-in supports reading and writing of binary images and 8-bit gray scale images. read-only support is provided for 4-bit gray scale images. The color table is ignored and the pixel values are taken as literal gray scale values.</dd>
</dl>

<p>Recognized file extensions: .BMP, .bmp</p>

<p>Supported element types:</p><p>binary data, unsigned 8 bit</p>
 <dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>dicom</b></dt> 
<dd>2D image io for DICOM</dd>
</dl>

<p>Recognized file extensions: .DCM, .dcm</p>

<p>Supported element types:</p><p>signed 16 bit, unsigned 16 bit</p>
 <dl> 
<dt><b>exr</b></dt> 
<dd>a 2dimage io plugin for OpenEXR images</dd>
</dl>

<p>Recognized file extensions: .EXR, .exr</p>

<p>Supported element types:</p><p>unsigned 32 bit, floating point 32 bit</p>
 <dl> 
<dt><b>jpg</b></dt> 
<dd>a 2dimage io plugin for jpeg gray scale images</dd>
</dl>

<p>Recognized file extensions: .JPEG, .JPG, .jpeg, .jpg</p>

<p>Supported element types:</p><p>unsigned 8 bit</p>
 <dl> 
<dt><b>png</b></dt> 
<dd>a 2dimage io plugin for png images</dd>
</dl>

<p>Recognized file extensions: .PNG, .png</p>

<p>Supported element types:</p><p>binary data, unsigned 8 bit, unsigned 16 bit</p>
 <dl> 
<dt><b>raw</b></dt> 
<dd>RAW 2D-image output support</dd>
</dl>

<p>Recognized file extensions: .RAW, .raw</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>tif</b></dt> 
<dd>TIFF 2D-image input/output support</dd>
</dl>

<p>Recognized file extensions: .TIF, .TIFF, .tif, .tiff</p>

<p>Supported element types:</p><p>binary data, unsigned 8 bit, unsigned 16 bit, unsigned 32 bit</p>
 <dl> 
<dt><b>vista</b></dt> 
<dd>a 2dimage io plugin for vista images</dd>
</dl>

<p>Recognized file extensions: .-, .V, .VISTA, .v, .vista</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <h2>EXAMPLE</h2>
<p>Combine image A.exr and image B.exr by adding the intensity values and save the output to sum.exr.</p>
<p>mia-2dimagecombiner -i A.exr -r B.exr -o sum.exr -p add</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
