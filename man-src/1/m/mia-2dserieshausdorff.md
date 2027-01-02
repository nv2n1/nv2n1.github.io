---
title: "mia-2dserieshausdorff(1)"
name: "mia-2dserieshausdorff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dserieshausdorff/"
description: "mia-2dserieshausdorff – Evaluate Hausdorff distance between segmentation sets."
---

<p>mia-2dserieshausdorff – Evaluate Hausdorff distance between segmentation sets.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dserieshausdorff -i &lt;in-file&gt; -r &lt;ref-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dserieshausdorff</b> Get the per-slice Hausdorff distance of a segmentation with respect to a given reference segmentation set.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input segmentation set  </dd> 
<dt>-r --ref-file=(input, required); string</dt> 
<dd>reference segmentation set  </dd> 
<dt>-k --skip=0</dt> 
<dd>skip images at the beginning  </dd>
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
<p>Evaluate the per-frame Hausdorff distance of the segmentations of set segment.set with respect to the segmentation set reference.set skipping two images at the beginning.</p>
<p>mia-2dserieshausdorff -i segment.set -r reference.set -k 2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
