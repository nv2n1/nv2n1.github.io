---
title: "mia-2dsegment-local-cmeans(1)"
name: "mia-2dsegment-local-cmeans"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dsegment-local-cmeans/"
description: "mia-2dsegment-local-cmeans – Run a c-means segmentation of a 2D image."
---

<p>mia-2dsegment-local-cmeans – Run a c-means segmentation of a 2D image.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dsegment-local-cmeans -i &lt;in-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dsegment-local-cmeans</b> This program runs the segmentation of a 2D image by applying a localized c-means approach that helps to overcome intensity inhomogeneities in the image. The approach evaluates a global c-means clustering, and then separates the image into overlapping regions where more c-means iterations are run only including the locally present classes, i.e. the classes that relatively contain more pixels than a given threshold. This program implements a 2D prototype of the algorithm described in:</p>

<p><a href="https://doi.org/10.7717/peerj.4374">Dunmore CJ, Wollny G, Skinner MM. (2018) MIA-Clustering: a novel method for segmentation of paleontological material. PeerJ 6:e4374.</a></p>
 <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>image to be segmented <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-o --out-file=(output); io</dt> 
<dd>class label image based on merging local labels <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-G --out-global-crisp=(output); io</dt> 
<dd>class label image based on global segmentation <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-C --class-prob=(output); io</dt> 
<dd>class probability image file, filetype must support floating point multi-frame images <br/> For supported file types see PLUGINS:2dimage/io</dd>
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
<dt>-g --grid-spacing=15; int in [3, inf)</dt> 
<dd>Spacing of the grid used to modulate the intensity inhomogeneities  </dd> 
<dt>-c --cmeans=kmeans:nc=3</dt> 
<dd>c-means initializer <br/> For supported plugins see PLUGINS:1d/cmeans</dd> 
<dt>-e --c-means-epsilon=0.0001; float in (0, inf)</dt> 
<dd>c-means breaking condition for update tolerance  </dd> 
<dt>-t --relative-cluster-threshold=0.02; double in [0, 1)</dt> 
<dd>threshold to ignore classes when initializing the local cmeans from the global one.  </dd>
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
<p>Run the segmentation on image test.png using three classes, local regions of 40 pixels (grid width 20 pixels), and a class ignore threshold of 0.01.</p>
<p>mia-2dsegment-local-cmeans -i test.png -o label.png -n 3 -g 20 -t 0.01</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
