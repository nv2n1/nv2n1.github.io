---
title: "mia-meshfilter(1)"
name: "mia-meshfilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-meshfilter/"
description: "mia-meshfilter – Run filters on a 3D mesh."
---

<p>mia-meshfilter – Run filters on a 3D mesh.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-meshfilter -i &lt;in-file&gt; -o &lt;out-file&gt; [options] &lt;PLUGINS:mesh/filter&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-meshfilter</b> This program runs a series filters on a given input mesh. The filters are given as extra parameters on the command line and are run in the order in which they are given. To obtain a list of available filters you may run <br/> 'mia-plugin-help mesh/filter' from the command line</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input mesh to be filtered <br/> For supported file types see PLUGINS:mesh/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output mesh that have been filtered <br/> For supported file types see PLUGINS:mesh/io</dd>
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
</dl> <h2>PLUGINS: mesh/filter</h2>
<dl> 
<dt><b>addscale</b></dt> 
<dd>This filter sorts sets the scale parameter for each vertex from a 3D image. Image and mesh are expected to be in the same physical coordinate space., supported parameters are:</dd>
</dl>

<p><i>img</i> =(required, string)</p><p>3DImage that contains the scale values as a volume image..</p> <dl> 
<dt><b>deltribynormal</b></dt> 
<dd>This filter deletes all triangles that have a normal that differs by the given angle from the provided direction., supported parameters are:</dd>
</dl>

<p><i>angle</i> = 5; float</p><p>Tolerance angle (in degree) that the normal can diviate from the provided direction..</p> <p><i>dir</i> =(required, 3dfvector)</p><p>Direction the triangle normals are expected to point to. The orientation of the vector is taken into account..</p> <dl> 
<dt><b>scale</b></dt> 
<dd>This plug-in provides a filter to scale triangulat meshes by a given strategy, supported parameters are:</dd>
</dl>

<p><i>anisoscale</i> = [[1,1,1]]; 3dfvector</p><p>Ansiotropic scaling parameter..</p> <p><i>box-end</i> = [[256,256,256]]; 3dfvector</p><p>Box end for fitbox scaling..</p> <p><i>box-start</i> = [[0,0,0]]; 3dfvector</p><p>Box start for fitbox scaling..</p> <p><i>isoscale</i> = 1; float</p><p>Isotropic scaling parameter..</p> <p><i>shift</i> = [[0,0,0]]; 3dfvector</p><p>Shift mesh after scaling..</p> <p><i>strategy</i> = iso-linear; dict</p><p>Isotropic scaling parameter.. Supported values are:</p><p><i>iso-linear</i> ‐ Scale and shirt the mesh by scaling it isotropically as given by parameter 'isoscale' and apply a shift as given by parameter 'shift'</p>
<p><i>aniso-linear</i> ‐ Scale and shirt the mesh by scaling it anisotropically as given by parameter 'anisoscale' and apply a shift as given by parameter 'shift'</p>
<p><i>iso-fitbox</i> ‐ Fit the mesh into the given box by shifting it and apply isotropic scaling. The box is given by the parameters 'box-start' for upper, left, frontal corner, and 'box-end' for the lower, right back corner</p>
<p><i>aniso-fitbox</i> ‐ Fit the mesh into the given box by shifting it and apply anisotropic scaling. The box is given by the parameters 'box-start' for upper, left, frontal corner, and 'box-end' for the lower, right back corner</p>
 <dl> 
<dt><b>selectbig</b></dt> 
<dd>This filter selects the component with the highest number of triangles from a mesh that is actually composed of disconnected components. Components are considered to be disconnected if they don't share a common edge (they might share a common vertex though</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>vtxsort</b></dt> 
<dd>This filter sorts the vertices of a mesh according to the given direction. Specifically, the dot product between the given direction and the vertices will be ordered ascending, supported parameters are:</dd>
</dl>

<p><i>dir</i> = [[0,0,1]]; 3dfvector</p><p>Sorting direction,.</p> <h2>PLUGINS: mesh/io</h2>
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
<p>Run an isotropic scaling on input.vmesh to fit it into the box defined by the corners &lt;0,0,0&gt; - &lt;128,128,128&gt; and save the result to output.vmesh</p>
<p>mia-meshfilter -i input.vmesh -o output.vmesh scale:strategy=iso-fitbox,box-start=[&lt;0,0,0&gt;],box-end=[&lt;128,128,128&gt;]</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
