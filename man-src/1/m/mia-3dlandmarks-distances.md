---
title: "mia-3dlandmarks-distances(1)"
name: "mia-3dlandmarks-distances"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dlandmarks-distances/"
description: "mia-3dlandmarks-distances – Evaluate per landmark distances between 3D landmark sets."
---

<p>mia-3dlandmarks-distances – Evaluate per landmark distances between 3D landmark sets.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dlandmarks-distances -i &lt;in-file-1&gt; -o &lt;in-file-2&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dlandmarks-distances</b> Evaluate Euclidian distances between the corresponding landmarks in two landmark sets. The programs prints out only values for landmarks that are available and have location values in both sets</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file-1=(input, required); io</dt> 
<dd>input landmark set 1 <br/> For supported file types see PLUGINS:3dlandmarklist/io</dd> 
<dt>-o --in-file-2=(input, required); io</dt> 
<dd>input landmark set 2 <br/> For supported file types see PLUGINS:3dlandmarklist/io</dd>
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
 <h2>EXAMPLE</h2>
<p>Evaluate the distance between the landmarks in set input1.lmx and input2.lmx and write the result to stdout</p>
<p>mia-3dlandmarks-distances -1 input1.lmx -2 input2.v</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
