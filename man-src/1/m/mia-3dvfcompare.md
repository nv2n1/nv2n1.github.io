---
title: "mia-3dvfcompare(1)"
name: "mia-3dvfcompare"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dvfcompare/"
description: "mia-3dvfcompare – Compare two Vectorfields."
---

<p>mia-3dvfcompare – Compare two Vectorfields.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dvfcompare -1 &lt;in-file-1&gt; -2 &lt;in-file-2&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dvfcompare</b> Compare two vector fields and print the out the difference norm per pixel to cout it it is larger than delta.</p> <h2>OPTIONS</h2> <dl> 
<dt>-1 --in-file-1=(input, required); io</dt> 
<dd>input vector field 1 <br/> For supported file types see PLUGINS:3dvf/io</dd> 
<dt>-2 --in-file-2=(input, required); io</dt> 
<dd>input vector field 2 <br/> For supported file types see PLUGINS:3dvf/io</dd> 
<dt>-d --delta=0</dt> 
<dd>Maximum difference between vector to be ignored  </dd>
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
</dl> <h2>PLUGINS: 3dvf/io</h2>
<dl> 
<dt><b>cvista</b></dt> 
<dd>obsolete 3d vector field io plugin for range compressend vista (saving not supported)</dd>
</dl>

<p>Recognized file extensions: .CVF, .cvf</p>

<p>Supported element types:</p><p>floating point 32 bit</p>
 <dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>a 3d vector field io plugin for vista</dd>
</dl>

<p>Recognized file extensions: .V, .VF, .v, .vf</p>

<p>Supported element types:</p><p>floating point 32 bit</p>
 <dl> 
<dt><b>vtk</b></dt> 
<dd>3D Vector field in- and output (experimental). No attributes are stored or read.</dd>
</dl>

<p>Recognized file extensions: .VTK, .VTKVF, .vtk, .vtkvf</p>

<p>Supported element types:</p><p>floating point 32 bit</p>
 <h2>EXAMPLE</h2>
<p>Compare vector fields vf1.v and vf2.v and print out all differences above 0.01.</p>
<p>mia-3dvfcompare -1 vf1.v -2 vf2.v -d 0.01</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
