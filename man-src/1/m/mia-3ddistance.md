---
title: "mia-3ddistance(1)"
name: "mia-3ddistance"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3ddistance/"
description: "mia-3ddistance – Evaluate the distance between two binary shapes."
---

<p>mia-3ddistance – Evaluate the distance between two binary shapes.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3ddistance -i &lt;in-file&gt; -r &lt;ref-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3ddistance</b> This program takes two binary masks as input and evaluates the distance of one mask with respect to the other in voxel space. The output is given as text file with the coordinates of the source voxels and their distance to the reference mask. Correction for voxel size must be done after processing.</p> <h2>OPTIONS</h2> <h3>File IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input image(s) that contain the source pixel mask  </dd> 
<dt>-r --ref-file=(input, required); string</dt> 
<dd>reference mask to evaluate the distance from  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output file name  </dd>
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
</dl> <h3>Test</h3> <dl> 
<dt> --self-test</dt> 
<dd>run a self test  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Evaluate the distance of the mask given in the images srcXXXX.png to the mask given in refXXXX.png and save the result to distances.txt</p>
<p>mia-3ddistance -i srcXXXX.png -r refXXXX.png -o distances.txt</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
