---
title: "mia-raw2image(1)"
name: "mia-raw2image"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-raw2image/"
description: "mia-raw2image – Convert raw data into a 2D image"
---

<p>mia-raw2image – Convert raw data into a 2D image</p> <h2>SYNOPSIS</h2>
<pre><code>mia-raw2image -i &lt;in-file&gt; -o &lt;out-file&gt; -s &lt;size&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-raw2image</b> This program is used to convert raw data to a 2D file format.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input file name  </dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output file name <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-r --repn=ubyte</dt> 
<dd>input pixel type  </dd>
</dl>
<p><i>bit</i> ‐ binary data</p>
<p><i>sbyte</i> ‐ signed 8 bit</p>
<p><i>ubyte</i> ‐ unsigned 8 bit</p>
<p><i>sshort</i> ‐ signed 16 bit</p>
<p><i>ushort</i> ‐ unsigned 16 bit</p>
<p><i>sint</i> ‐ signed 32 bit</p>
<p><i>uint</i> ‐ unsigned 32 bit</p>
<p><i>slong</i> ‐ signed 64 bit</p>
<p><i>ulong</i> ‐ unsigned 64 bit</p>
<p><i>float</i> ‐ floating point 32 bit</p>
<p><i>double</i> ‐ floating point 64 bit</p>
<p><i>none</i> ‐ no pixel type defined</p>
<dl> 
<dt>-b --big-endian</dt> 
<dd>input data is big endian  </dd> 
<dt>-f --scale=[1,1]</dt> 
<dd>scale of input pixels &lt;FX,FY&gt;  </dd> 
<dt>-s --size=(required); 2dbounds</dt> 
<dd>size of input &lt;NX,NY&gt;  </dd> 
<dt>-k --skip=0</dt> 
<dd>skip number of bytes from beginning of file  </dd>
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
 <h2>EXAMPLE</h2>
<p>Convert a data set data.raw of size &lt;10,20&gt; of short integer data with a pixel size of &lt;1.2, 2.3&gt; to a PNG file image.png</p>
<p>mia-raw2image -i data.raw -o image.png -s '&lt;10,20&gt;' -k '&lt;1.2,2.3&gt;' -r ushort</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
