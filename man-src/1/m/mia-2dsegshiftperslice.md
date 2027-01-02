---
title: "mia-2dsegshiftperslice(1)"
name: "mia-2dsegshiftperslice"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dsegshiftperslice/"
description: "mia-2dsegshiftperslice – Translate a segmentation by the given amount."
---

<p>mia-2dsegshiftperslice – Translate a segmentation by the given amount.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dsegshiftperslice -i &lt;in-file&gt; -o &lt;out-file&gt; -S &lt;shift&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dsegshiftperslice</b> This program move the segmentation(s) of an image series by using a shift that is given on a per-slice base. The program can be used to correct the segmentation of the images if a linear registration was executed that only applies a translation and does not correct the segmentation automatically.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input segmentation set  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output segmentation set  </dd> 
<dt>-g --image-file=crop</dt> 
<dd>output image filename base  </dd> 
<dt>-S --shift=(required); string</dt> 
<dd>shift of segmentation - base name  </dd>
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
</dl> <h2>EXAMPLE</h2>
<p>Shirt the segmentation given in set segment.set by files shiftXXXX.txt and store the result in shifted.set. Note, the numbering of the shiftXXXX.txx files must coincide.</p>
<p>mia-2dsegshiftperslice -i segment.set -o shifted.set -g shifted -S shift</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
