---
title: "mia-2dfuzzysegment(1)"
name: "mia-2dfuzzysegment"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dfuzzysegment/"
description: "mia-2dfuzzysegment – A fuzzy c-means segmentation of a 2D image"
---

<p>mia-2dfuzzysegment – A fuzzy c-means segmentation of a 2D image</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dfuzzysegment -i &lt;in-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dfuzzysegment</b> This program runs a combined fuzzy c-means clustering and B-field correction to facilitate a fuzzy segmentation of 2D image. cf D.L. Pham and J.L.Prince, &quot;An adaptive fuzzy C-means algorithm for image segmentation in the presence of intensity inhomogeneities&quot;, Pat. Rec. Let., 20:57-68,1999</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input image(s) to be segmented <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-c --cls-file=(output); io</dt> 
<dd>output class probability images (floating point values and multi-image) <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-o --b0-file=(output); io</dt> 
<dd>image corrected for intensity non-uniformity <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-g --gain-file=(output); io</dt> 
<dd>gain field (floating point valued) <br/> For supported file types see PLUGINS:2dimage/io</dd>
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
</dl> <h3>Parameters</h3> <dl> 
<dt>-n --no-of-classes=3</dt> 
<dd>number of classes  </dd> 
<dt>-r --residuum=0.1</dt> 
<dd>relative residuum  </dd> 
<dt> --l1=200000</dt> 
<dd>Penalize magnitude of intensity inhomogeinity correction  </dd> 
<dt> --l2=2e+06</dt> 
<dd>Smoothness of intensity inhomogeinity correction  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>PLUGINS: 2dimage/io</h2>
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
<p>Run a 5-class segmentation over input image input.v and store the class probability images in cls.v and the B0-field corrected image in b0.v.</p>
<p>mia-2dfuzzysegment -i input.v -c 5 -o b0.v -c cls.v</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
