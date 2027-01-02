---
title: "mia-3dimagecreator(1)"
name: "mia-3dimagecreator"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dimagecreator/"
description: "mia-3dimagecreator – Create a synthetic 3D image."
---

<p>mia-3dimagecreator – Create a synthetic 3D image.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dimagecreator -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dimagecreator</b> This program creates a 3D image that contains an object created by one of the object creator plug-ins (creator/3dimage)</p> <h2>OPTIONS</h2> <dl> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output file for create object <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-s --size=[128,128,128]</dt> 
<dd>size of the object  </dd> 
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
<dt>-j --object=sphere</dt> 
<dd>object to be created <br/> For supported plugins see PLUGINS:3dimage/creator</dd>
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
</dl> <h2>PLUGINS: 3dimage/creator</h2>
<dl> 
<dt><b>lattic</b></dt> 
<dd>3D lattic creation program, supported parameters are:</dd>
</dl>

<p><i>fx</i> = 16; float in [1, 64]</p><p>frequency in x-dir.</p> <p><i>fy</i> = 16; float in [1, 64]</p><p>frequency in y-dir.</p> <p><i>fz</i> = 16; float in [1, 64]</p><p>frequency in z-dir.</p> <dl> 
<dt><b>sphere</b></dt> 
<dd>3D sphere creation program, supported parameters are:</dd>
</dl>

<p><i>f</i> = 2; float in [0, 10]</p><p>spherical change frequency.</p> <p><i>p</i> = 2; float in [0.1, 100]</p><p>spherical shape parameter (2.0 = sphere).</p> <h2>PLUGINS: 3dimage/io</h2>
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
<p>Create an image output.v of size &lt;64,128,256&gt; that contains a lattic with frequencys 8, 16, and 4 in x, y and, z-direction respectively.</p>
<p>mia-3dimagecreator -o lattic.v -j lattic:fx=8,fy=16,fz=4 -s &quot;&lt;64,128,256&gt;&quot;</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
