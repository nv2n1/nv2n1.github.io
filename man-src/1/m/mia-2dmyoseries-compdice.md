---
title: "mia-2dmyoseries-compdice(1)"
name: "mia-2dmyoseries-compdice"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dmyoseries-compdice/"
description: "mia-2dmyoseries-compdice – Evaluate the dice index between segmentations."
---

<p>mia-2dmyoseries-compdice – Evaluate the dice index between segmentations.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dmyoseries-compdice -1 &lt;first&gt; -2 &lt;second&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dmyoseries-compdice</b> This program is used to evaluate the per-frame dice index of segmented regions of two image series</p> <h2>OPTIONS</h2> <dl> 
<dt>-1 --first=(input, required); string</dt> 
<dd>first segmentation set  </dd> 
<dt>-2 --second=(input, required); string</dt> 
<dd>second segmentation set  </dd> 
<dt>-k --skip=2</dt> 
<dd>images to skip atthe begin of the series  </dd>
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
<p>Evaluate the per-frame dice index of the segmentations of set segment.set with respect to the segmentation set reference.set skipping two images at the beginning.</p>
<p>mia-2dmyoseries-compdice -i segment.set -r reference.set -k 2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
