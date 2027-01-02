---
title: "mia-3dfluid(1)"
name: "mia-3dfluid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dfluid/"
description: "mia-3dfluid – Fluid dynamic 3D registration"
---

<p>mia-3dfluid – Fluid dynamic 3D registration</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dfluid -i &lt;in-image&gt; -r &lt;ref-image&gt; -o &lt;out-transformation&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dfluid</b> This program is used for non-rigid registration based on fluid dynamics as described in:</p>

<p><a href="https://doi.org/10.1109/TMI.2002.803113">Wollny, G. and Kruggel, F., 'Computational cost of non-rigid registration algorithms based on fluid dynamics', IEEE Transactions on Medical Imaging, 11(8), pp. 946-952, 2002.</a></p>
<p> <br/> It uses SSD as the sole registration criterion.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-image=(input, required); io</dt> 
<dd>input image <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-r --ref-image=(input, required); io</dt> 
<dd>reference image <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-o --out-transformation=(output, required); io</dt> 
<dd>output transformation comprising the registering transformation field <br/> For supported file types see PLUGINS:3dtransform/io</dd> 
<dt>-d --out-image=(output); io</dt> 
<dd>save deformed image <br/> For supported file types see PLUGINS:3dimage/io</dd>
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
</dl> <h3>Registration parameters</h3> <dl> 
<dt> --disable-multigrid</dt> 
<dd>disable multi-grid processing  </dd> 
<dt> --disable-fullres</dt> 
<dd>disable processing on the full resolution image  </dd> 
<dt> --lambda=1</dt> 
<dd>elasticy constant  </dd> 
<dt> --mu=1</dt> 
<dd>elasticy constant  </dd> 
<dt>-s --start-size=16</dt> 
<dd>initial multigrided size  </dd> 
<dt>-m --method=sora</dt> 
<dd>method for solving PDE  </dd>
</dl>
<p><i>sor</i> ‐ successive overrelaxation</p>
<p><i>sora</i> ‐ Gauss Southwell relexation</p>
<dl> 
<dt> --step=0.8</dt> 
<dd>Initial stepsize  </dd> 
<dt>-p --interpolator=bspline:d=3</dt> 
<dd>image interpolator kernel <br/> For supported plugins see PLUGINS:1d/splinekernel</dd> 
<dt> --relax=1</dt> 
<dd>overrelaxation factor vor method sor  </dd> 
<dt> --maxiter=10</dt> 
<dd>maximum iterations  </dd> 
<dt> --epsilon=0.01</dt> 
<dd>truncation condition  </dd> 
<dt> --matter=4</dt> 
<dd>intensity above which real matter is assumed (experimental)  </dd>
</dl> <h2>PLUGINS: 1d/splinekernel</h2>
<dl> 
<dt><b>bspline</b></dt> 
<dd>B-spline kernel creation , supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [0, 5]</p><p>Spline degree.</p> <dl> 
<dt><b>omoms</b></dt> 
<dd>OMoms-spline kernel creation, supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: 3dimage/io</h2>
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
 <h2>PLUGINS: 3dtransform/io</h2>
<dl> 
<dt><b>bbs</b></dt> 
<dd>Binary (non-portable) serialized IO of 3D transformations</dd>
</dl>

<p>Recognized file extensions: .bbs</p>

<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>Vista storage of 3D transformations</dd>
</dl>

<p>Recognized file extensions: .v, .v3dt</p>

<dl> 
<dt><b>xml</b></dt> 
<dd>XML serialized IO of 3D transformations</dd>
</dl>

<p>Recognized file extensions: .x3dt</p>
 <h2>EXAMPLE</h2>
<p>Register image test.v to image ref.v and write the deformation vector field regfield.v. Start registration at the smallest size above 16 pixel.</p>
<p>mia-3dfluid -i test.v -r ref.v -o regfield.v -s 16</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
