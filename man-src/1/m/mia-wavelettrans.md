---
title: "mia-wavelettrans(1)"
name: "mia-wavelettrans"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-wavelettrans/"
description: "mia-wavelettrans – Column wise wavelet transform"
---

<p>mia-wavelettrans – Column wise wavelet transform</p> <h2>SYNOPSIS</h2>
<pre><code>mia-wavelettrans -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-wavelettrans</b> This program runs the a column-wise discret wavelet forward transform on the data given by an input text file.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input data set  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output data set  </dd> 
<dt>-s --save-wave=(output); string</dt> 
<dd>base name of the output files that will store the wavelet coefficients as matrix  </dd>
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
</dl> <h3>Wavelet</h3> <dl> 
<dt>-w --wavelet=c-daubechies</dt> 
<dd>wavelet to be used  </dd>
</dl>
<p><i>haar</i> ‐ HAAR wavelet</p>
<p><i>c-haar</i> ‐ HAAR wavelet (centered)</p>
<p><i>daubechies</i> ‐ Daubechies wavelet</p>
<p><i>c-daubechies</i> ‐ Daubechies wavelet (centered)</p>
<p><i>bspline</i> ‐ B-Spline wavelet</p>
<p><i>c-bspline</i> ‐ B-Spline wavelet (centered)</p>
<dl> 
<dt>-m --member=10</dt> 
<dd>wavelet member ID  </dd>
</dl> <h2>EXAMPLE</h2>
<p>mia-wavelettrans</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
