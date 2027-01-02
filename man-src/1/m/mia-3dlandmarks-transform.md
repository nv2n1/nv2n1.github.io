---
title: "mia-3dlandmarks-transform(1)"
name: "mia-3dlandmarks-transform"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dlandmarks-transform/"
description: "mia-3dlandmarks-transform – Transform 3D landmark positions."
---

<p>mia-3dlandmarks-transform – Transform 3D landmark positions.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dlandmarks-transform -i &lt;in-file&gt; -o &lt;out-file&gt; -t &lt;transformation&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dlandmarks-transform</b> Transform the locations of the landmarks by means of a given 3D transformation. Note, landmark transformations do the inverse of an image transformation (in a manner of speaking), i.e. given a transformation V(x) in an image transformation the pixel intensity at x is set to the original intensity at V(x), while a landmark at x is moved to V(x).</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input landmark set <br/> For supported file types see PLUGINS:3dlandmarklist/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output landmark set <br/> For supported file types see PLUGINS:3dlandmarklist/io</dd> 
<dt>-t --transformation=(input, required); io</dt> 
<dd>transformation file <br/> For supported file types see PLUGINS:3dtransform/io</dd>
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
</dl> <h2>PLUGINS: 3dlandmarklist/io</h2>
<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>lmx</b></dt> 
<dd>IO plugin to load and store 3D landmark lists</dd>
</dl>

<p>Recognized file extensions: .lmx</p>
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
<p>Transform the landmarks given in input.lmx by applying the transformation stored in trans.v and store the result in output.lmx</p>
<p>mia-3dlandmarks-transform -i input.lmx -t trans.v -o output.lmx</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
