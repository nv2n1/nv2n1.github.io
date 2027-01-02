---
title: "mia-2dmyocard-ica(1)"
name: "mia-2dmyocard-ica"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dmyocard-ica/"
description: "mia-2dmyocard-ica – Run an ICA analysis on a series of 2D images"
---

<p>mia-2dmyocard-ica – Run an ICA analysis on a series of 2D images</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dmyocard-ica -i &lt;in-base&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dmyocard-ica</b> This program is used to run a ICA on a series of myocardial perfusion images to create sythetic references that can be used for motion correction by image registration. If the aim is to run a full motion compensation then it is better to create a segmentation set and use mia-2dmyoica-nonrigid. If the input data is given by means of a segmentation set, then on can also use mia-2dmyocard-icaseries. This program is essentially used to test different options on how to run the ICA forreference image creation.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-base=(input, required); io</dt> 
<dd>input file name ofolloing pattern nameXXXX.ext X=numbers <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt> --coefs=</dt> 
<dd>output mixing coefficients to this file  </dd> 
<dt>-o --out-base=(output); string</dt> 
<dd>output file name base  </dd> 
<dt>-t --type=exr</dt> 
<dd>output file type  </dd>
</dl>
<p><i>Supported values are:(</i> -, @, BMP, DCM, EXR, JPEG, JPG, PNG, RAW, TIF, TIFF, V, VISTA, bmp, dcm, exr, jpeg, jpg, png, raw, tif, tiff, v, vista, )</p>
<dl> 
<dt>-k --skip=2</dt> 
<dd>skip images at beginning of series  </dd> 
<dt>-e --end=60</dt> 
<dd>last image in series  </dd> 
<dt>-C --components=0</dt> 
<dd>nr. of components, 0=estimate automatically  </dd> 
<dt>-m --strip-mean</dt> 
<dd>strip mean image from series  </dd> 
<dt>-f --save-features=</dt> 
<dd>save feature image  </dd> 
<dt>-p --strip-periodic</dt> 
<dd>strip only periodic component  </dd> 
<dt> --fastica=internal</dt> 
<dd>FastICA implementationto be used <br/> For supported plugins see PLUGINS:fastica/implementation</dd> 
<dt>-x --max-ica-iterations=0</dt> 
<dd>max ICA solver iterations  </dd> 
<dt>-n --ica-normalize</dt> 
<dd>ica_normalize feature images  </dd> 
<dt> --all-features=</dt> 
<dd>save all feature images to  </dd> 
<dt>-L --LV-crop-amp=0</dt> 
<dd>LV crop mask amplification, 0.0 = don't crop  </dd>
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
 <h2>PLUGINS: fastica/implementation</h2>
<dl> 
<dt><b>internal</b></dt> 
<dd>This is the MIA implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>itpp</b></dt> 
<dd>This is the IT++ implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p> <h2>EXAMPLE</h2>
<p>Evaluate the synthetic references from images imageXXXX.exr and save them to refXXXX.exr by using five independent components, mean stripping, normalizing, and skipping 2 images.</p>
<p>mia-2dmyocard-ica -i imageXXXX.exr -o ref -k 2 -C 5 -m -n</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
