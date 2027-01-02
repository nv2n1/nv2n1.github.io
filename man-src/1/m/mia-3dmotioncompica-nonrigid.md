---
title: "mia-3dmotioncompica-nonrigid(1)"
name: "mia-3dmotioncompica-nonrigid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dmotioncompica-nonrigid/"
description: "mia-3dmotioncompica-nonrigid – Non-linear registration of a series of 3D images."
---

<p>mia-3dmotioncompica-nonrigid – Non-linear registration of a series of 3D images.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dmotioncompica-nonrigid -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dmotioncompica-nonrigid</b> This program implements a 3D version of the motion compensation algorithm described in</p>

<p><a href="https://doi.org/10.1016/j.media.2012.02.004">Wollny G, Kellman P, Santos A, Ledesma-Carbayo M-J, &quot;Automatic Motion Compensation of Free Breathing acquired Myocardial Perfusion Data by using Independent Component Analysis&quot; Medical Image Analysis, 2012</a></p>
 <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input images of consecutively numbered filed (nameXXXX.ext) <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output image name (as C format string including a %04d in order to define the file numbering) <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt> --save-refs=</dt> 
<dd>save reference images, the given string is used as file name base, the number pattern follows the input images, and the output format is always 'vista'  </dd> 
<dt> --save-regs=</dt> 
<dd>save intermediate registered images, the given string is used as file name base, the number pattern follows the input images, and the output format is always 'vista'  </dd> 
<dt> --save-coeffs=</dt> 
<dd>save mixing matrix to a text file  </dd> 
<dt> --save-features=</dt> 
<dd>save feature images as PNG  </dd>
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
</dl> <h3>ICA</h3> <dl> 
<dt> --fastica=internal</dt> 
<dd>FastICA implementationto be used <br/> For supported plugins see PLUGINS:fastica/implementation</dd> 
<dt>-C --components=0</dt> 
<dd>ICA components 0 = automatic estimation  </dd> 
<dt> --no-normalize</dt> 
<dd>don't normalized ICs  </dd> 
<dt> --no-meanstrip</dt> 
<dd>don't strip the mean from the mixing curves  </dd> 
<dt>-k --skip=0</dt> 
<dd>skip images at the beginning of the series e.g. because as they are of other modalities  </dd> 
<dt>-m --max-ica-iter=400</dt> 
<dd>maximum number of iterations in ICA  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h3>Registration</h3> <dl> 
<dt>-O --optimizer=gsl:opt=gd,step=0.1</dt> 
<dd>Optimizer used for minimization  </dd> 
<dt>-a --start-c-rate=32</dt> 
<dd>start coefficinet rate in spines, gets divided by --c-rate-divider with every pass  </dd> 
<dt> --c-rate-divider=4</dt> 
<dd>cofficient rate divider for each pass  </dd> 
<dt>-d --start-divcurl=20</dt> 
<dd>start divcurl weight, gets divided by --divcurl-divider with every pass  </dd> 
<dt> --divcurl-divider=4</dt> 
<dd>divcurl weight scaling with each new pass  </dd> 
<dt>-w --imagecost=image:weight=1,cost=ssd,</dt> 
<dd>image cost  </dd> 
<dt>-l --mg-levels=3</dt> 
<dd>multi-resolution levels  </dd> 
<dt>-P --passes=3</dt> 
<dd>registration passes  </dd>
</dl> <h2>PLUGINS: 3dimage/io</h2>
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
<p>Register the perfusion series given in images imagesXXXX.v by using 4-class ICA estimation. Skip two images at the beginning, use at most 4 registration threads, a nlopt based optimizer and otherwiese use the default parameters. Store the result in registeredXXXX.v</p>
<p>mia-3dmotioncompica-nonrigid -i images0000.v -o registered%04d.v -k 2 -C 4 -t 4 -O nlopt:opt=ld-var1,xtola=0.001,ftolr=0.001,maxiter=300</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
