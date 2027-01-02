---
title: "mia-3dimageaddattributes(1)"
name: "mia-3dimageaddattributes"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dimageaddattributes/"
description: "mia-3dimageaddattributes – Add attributes to the meta data of a 3D image."
---

<p>mia-3dimageaddattributes – Add attributes to the meta data of a 3D image.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dimageaddattributes -i &lt;in-file&gt; -o &lt;out-file&gt; -a &lt;attr&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dimageaddattributes</b> This program appends all the meta-data attributes found in a 2D input image to a 3D image (if the output format supports such attributes). Attributes that are already present in the 3D image are not overwritten.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input image(s) to be filtered <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output image(s) with the added attributes <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-a --attr=(input, required); io</dt> 
<dd>2D image providing the attributes <br/> For supported file types see PLUGINS:2dimage/io</dd>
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
 <h2>PLUGINS: 3dimage/io</h2>
<dl> 
<dt><b>analyze</b></dt> 
<dd>Analyze 7.5 image</dd>
</dl>

<p>Recognized file extensions: .HDR, .hdr</p>

<p>Supported element types:</p><p>unsigned 8 bit, signed 16 bit, signed 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>dicom</b></dt> 
<dd>Dicom image series as 3D</dd>
</dl>

<p>Recognized file extensions: .DCM, .dcm</p>

<p>Supported element types:</p><p>signed 16 bit, unsigned 16 bit</p>
 <dl> 
<dt><b>hdf5</b></dt> 
<dd>HDF5 3D image IO</dd>
</dl>

<p>Recognized file extensions: .H5, .h5</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, signed 64 bit, unsigned 64 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>inria</b></dt> 
<dd>INRIA image</dd>
</dl>

<p>Recognized file extensions: .INR, .inr</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>mhd</b></dt> 
<dd>MetaIO 3D image IO using the VTK implementation (experimental).</dd>
</dl>

<p>Recognized file extensions: .MHA, .MHD, .mha, .mhd</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>nifti</b></dt> 
<dd>NIFTI-1 3D image IO. The orientation is transformed in the same way like it is done with 'dicomtonifti --no-reorder' from the vtk-dicom package.</dd>
</dl>

<p>Recognized file extensions: .NII, .nii</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, signed 64 bit, unsigned 64 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>vff</b></dt> 
<dd>VFF Sun raster format</dd>
</dl>

<p>Recognized file extensions: .VFF, .vff</p>

<p>Supported element types:</p><p>unsigned 8 bit, signed 16 bit</p>
 <dl> 
<dt><b>vista</b></dt> 
<dd>Vista 3D</dd>
</dl>

<p>Recognized file extensions: .-, .V, .VISTA, .v, .vista</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>vti</b></dt> 
<dd>3D image VTK-XML in- and output (experimental).</dd>
</dl>

<p>Recognized file extensions: .VTI, .vti</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>vtk</b></dt> 
<dd>3D VTK image legacy in- and output (experimental).</dd>
</dl>

<p>Recognized file extensions: .VTK, .VTKIMAGE, .vtk, .vtkimage</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <h2>EXAMPLE</h2>
<p>Append the attributes found in 2d.v to 3d.v and store the result in attr3d.v</p>
<p>mia-3dimageaddattributes -i 3d.v -o attr3d.v -a 2d.v</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
