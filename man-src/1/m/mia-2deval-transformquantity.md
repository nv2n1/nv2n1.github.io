---
title: "mia-2deval-transformquantity(1)"
name: "mia-2deval-transformquantity"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2deval-transformquantity/"
description: "mia-2deval-transformquantity – Evaluate derivative of a transformation"
---

<p>mia-2deval-transformquantity – Evaluate derivative of a transformation</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2deval-transformquantity -i &lt;in-file&gt; -o &lt;out-file&gt; -t &lt;transformation&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2deval-transformquantity</b> Get derivative a transformation obtained by using image registration for any given positions in 2D. The position data is given in CSV format: <br/> id;time;x;y;reserved The output data will be stored in a binary file with an ascii header describing the data. An example header is given below:</p>
<p>MIA tensorfield { <br/> dim=2 #number of dimensions of the data <br/> components=7 #number of components per element <br/> component_description=vector2,scalar,matrix2x2 #interpretation of components <br/> elements=20 #number of elements in file <br/> interpretation=strain #interpretation of elements (strain|derivative) <br/> style=sparse #storage style (sparse|grid) <br/> repn=float32 #representation of values <br/> size=1000 1000 #grid size of the transformation <br/> endian=low #endianess of binary data (low|big) }</p>
<p>This example header has to be interpreted like follows: two-dimensional data, each entry consists of 7 values the values etry consists of a 2D vector, a scalar, and a 2x2 matrix (saved in row-major format).The data records represent strain tensors, and only a sparse set of points is given. The values are given as single floating point (32 bit). The original transformation field corresponds to images of 1000x1000 pixels and the binary data is stored in low endian format.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input point set, if this parameter is given a sparse evaluation of the quantity will be done, otherwise the quantity is evaluated for each grid point of the transformation range.  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output strains file, for a format description see above.  </dd> 
<dt>-t --transformation=(input, required); io</dt> 
<dd>transformation of which the quantity will be evaluated. <br/> For supported file types see PLUGINS:2dtransform/io</dd>
</dl> <h3>Parameters</h3> <dl> 
<dt>-q --quantity=strain</dt> 
<dd>Specify the quantity to be evaluated at the given points  </dd>
</dl>
<p><i>derivative</i> ‐ Evaluate the transformation derivative at the given points</p>
<p><i>strain</i> ‐ Evaluate the strain tensor at the given points</p> <h3>Help &amp; Info</h3> <dl> 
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
</dl> <h2>PLUGINS: 2dtransform/io</h2>
<dl> 
<dt><b>bbs</b></dt> 
<dd>Binary (non-portable) serialized IO of 2D transformations</dd>
</dl>

<p>Recognized file extensions: .bbs</p>

<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>Vista storage of 2D transformations</dd>
</dl>

<p>Recognized file extensions: .v2dt</p>

<dl> 
<dt><b>xml</b></dt> 
<dd>XML serialized IO of 2D transformations</dd>
</dl>

<p>Recognized file extensions: .x2dt</p>
 <h2>EXAMPLE</h2>
<p>Derivative of the transformation change.v2df for each point given in input.csv are evaluated and written to output.s.</p>
<p>mia-2deval-transformquantity -i input.csv -o output.s --transformation change.v2df</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
