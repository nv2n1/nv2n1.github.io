---
title: "mia-2dstack-cmeans-presegment(1)"
name: "mia-2dstack-cmeans-presegment"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dstack-cmeans-presegment/"
description: "mia-2dstack-cmeans-presegment – Pre-classify the input image series by using a c-means estimator"
---

<p>mia-2dstack-cmeans-presegment – Pre-classify the input image series by using a c-means estimator</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dstack-cmeans-presegment -i &lt;in-file&gt; -o &lt;out-mask&gt; -L &lt;label&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dstack-cmeans-presegment</b> This program first evaluates a sparse histogram of an input image series, then runs a c-means classification over the histogram, and then estimates the mask for one (given) class based on class probabilities. This program accepts only images of eight or 16 bit integer pixels.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input image(s) to be filtered <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-p --out-probmap=(output); string</dt> 
<dd>Save probability map to this file  </dd> 
<dt>-t --type=png</dt> 
<dd>output file name type  </dd> 
<dt>-o --out-mask=(output, required); string</dt> 
<dd>output file name base  </dd>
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
<dt>-T --histogram-thresh=5; float in [0, 50]</dt> 
<dd>Percent of the extrem parts of the histogram to be collapsed into the respective last histogram bin.  </dd> 
<dt>-C --classes=kmeans:nc=3</dt> 
<dd>C-means class initializer <br/> For supported plugins see PLUGINS:1d/cmeans</dd> 
<dt>-S --seed-threshold=0.95; float in (0, 1)</dt> 
<dd>Probability threshold value to consider a pixel as seed pixel.  </dd> 
<dt>-L --label=(required); int in [0, 10]</dt> 
<dd>Class label to create the mask from  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>PLUGINS: 1d/cmeans</h2>
<dl> 
<dt><b>even</b></dt> 
<dd>C-Means initializer that sets the initial class centers as evenly distributed over [0,1], supported parameters are:</dd>
</dl>

<p><i>nc</i> =(required, ulong)</p><p>Number of classes to use for the fuzzy-cmeans classification.</p> <dl> 
<dt><b>kmeans</b></dt> 
<dd>C-Means initializer that sets the initial class centers by using a k-means classification, supported parameters are:</dd>
</dl>

<p><i>nc</i> =(required, ulong)</p><p>Number of classes to use for the fuzzy-cmeans classification.</p> <dl> 
<dt><b>predefined</b></dt> 
<dd>C-Means initializer that sets pre-defined values for the initial class centers, supported parameters are:</dd>
</dl>

<p><i>cc</i> =(required, vdouble)</p><p>Initial class centers fuzzy-cmeans classification (normalized to range [0,1]).</p> <h2>PLUGINS: 2dimage/io</h2>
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
<p>Run the program over images imageXXXX.png with the sparse histogram, threshold the lower 30% bins (if available), run cmeans with two classes on the non-zero pixels and then create the mask for class 1 as foregroundXXXX.png.</p>
<p>mia-2dstack-cmeans-presegment -i imageXXXX.png -o foreground -t png --histogram-tresh=30 --classes 2 --label 1</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
