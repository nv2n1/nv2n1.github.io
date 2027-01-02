---
title: "mia-3disosurface-from-stack(1)"
name: "mia-3disosurface-from-stack"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3disosurface-from-stack/"
description: "mia-3disosurface-from-stack – Extract an ist-surface froma a 3D image."
---

<p>mia-3disosurface-from-stack – Extract an ist-surface froma a 3D image.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3disosurface-from-stack -i &lt;in-image&gt; -o &lt;out-mesh&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3disosurface-from-stack</b> This program is used to extract an iso-surface from the input gray scale image given as slices.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-image=(input, required); string</dt> 
<dd>input image filename pattern  </dd> 
<dt>-o --out-mesh=(output, required); string</dt> 
<dd>output mesh  </dd>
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
</dl> <h3>Image options</h3> <dl> 
<dt>-s --iso-value=128</dt> 
<dd>iso-value of iso surface to be extracted  </dd>
</dl> <h3>Mesh options</h3> <dl> 
<dt>-f --max-faces=-1</dt> 
<dd>maximum number of Faces,  </dd> 
<dt>-e --max-edges=-1</dt> 
<dd>maximum number of Edges  </dd> 
<dt>-c --max-cost=0.1</dt> 
<dd>maximum cost for edge collaps  </dd> 
<dt>-r --ratio=4</dt> 
<dd>ratio of faces(edges) to target number, at which the optimization changes from edge-length to volume-optimized  </dd> 
<dt>-w --reverse-winding</dt> 
<dd>reverse the winding of the triangles in order to make normals point away from the high intensity area  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Extract the surface from an image set with numbers imageXXXX.png that corresponds to the value 30 and stop optimizing when the mesh consists of less than 100000 triangles.</p>
<p>mia-3disosurface-from-stack -i image0000.png -o mesh.vmesh -s 30 -f 100000</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
