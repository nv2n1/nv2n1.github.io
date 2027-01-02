---
title: "mia-mesh-to-maskimage(1)"
name: "mia-mesh-to-maskimage"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-mesh-to-maskimage/"
description: "mia-mesh-to-maskimage – Create a binary mask from the mesh surfac."
---

<p>mia-mesh-to-maskimage – Create a binary mask from the mesh surfac.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-mesh-to-maskimage -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-mesh-to-maskimage</b> This program converts a 3D mesh into a binary mask comprising the mesh surface. The output image size is either given on the command line or deducted from the mesh dimensions.</p> <h2>OPTIONS</h2> <h3>File I/O</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input mesh to be adapted <br/> For supported file types see PLUGINS:mesh/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output image containing the binary mask <br/> For supported file types see PLUGINS:3dimage/io</dd>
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
</dl> <h3>Properties</h3> <dl> 
<dt> --origin=[0,0,0]</dt> 
<dd>coordinate of pixel at index 0,0,0  </dd> 
<dt> --spacing=[1,1,1]</dt> 
<dd>voxel spacing in the output image, all values must be positive.  </dd> 
<dt> --size=[0,0,0]</dt> 
<dd>size of the output image (0,0,0 = deduct)  </dd>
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
 <h2>PLUGINS: mesh/io</h2>
<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>off</b></dt> 
<dd>plugin to load/store some Geomview OFF files. Supported is only the ASCII format 3D meshes with normales and per-vertex RGB colors. Alpha values and texture coordinates, as well as per face properties are ignored. Polygons are read and triangulated.</dd>
</dl>

<p>Recognized file extensions: .OFF, .off</p>

<dl> 
<dt><b>ply</b></dt> 
<dd>Ply triangle mesh input/output support</dd>
</dl>

<p>Recognized file extensions: .PLY, .ply</p>

<dl> 
<dt><b>stl</b></dt> 
<dd>STL mesh io plugin</dd>
</dl>

<p>Recognized file extensions: .STL, .stl</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>Vista/Simbio triangle mesh input/output support</dd>
</dl>

<p>Recognized file extensions: .-, .V, .VMESH, .v, .vmesh</p>

<dl> 
<dt><b>vtk</b></dt> 
<dd>A subset of VTK mesh in-and output: Triangle meshes are written, and triangle meshes and triangle strips are read. Additional per-vertex attributes are supported: 'normals', 'colors' for three component colors, and 'scale' for a scalar value attached to each vertex. The data is written by the vtkPolyDataWriter in binary format.</dd>
</dl>

<p>Recognized file extensions: .VTK, .VTKMESH, .vtk, .vtkmesh</p>
 <h2>EXAMPLE</h2>
<p>The input mesh input.vmesh is converted into the binary mask mask.v. The image size is set to 50,50,50 and the size is obtained automatically to include the whole mesh</p>
<p>mia-mesh-to-maskimage -i input.vmesh -o mask.v --origin 0,0,0</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
