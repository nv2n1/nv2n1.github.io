---
title: "mia-cmeans(1)"
name: "mia-cmeans"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-cmeans/"
description: "mia-cmeans – C-means classification of a histogram."
---

<p>mia-cmeans – C-means classification of a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-cmeans -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-cmeans</b> This Program reads a histogram from stdin and evaluates a cmeans classification of the intensity values into the given number of classes.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input file name containing the histogram  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output file name to store probabilities  </dd> 
<dt>-n --nclasses=3</dt> 
<dd>number of classes to partition into  </dd> 
<dt>-m --max-iter=100</dt> 
<dd>maximum number of iterations  </dd> 
<dt>-e --even-start</dt> 
<dd>start with centers evenly distributed over the histogram  </dd> 
<dt>-c --class-centers=</dt> 
<dd>initial class centers  </dd> 
<dt>-a --auto</dt> 
<dd>atomatic adaption of variance (experimental)  </dd> 
<dt>-t --cut-histo</dt> 
<dd>cut empty histogram at the end  </dd> 
<dt>-k --variance=1</dt> 
<dd>variance parameter  </dd> 
<dt> --self-test</dt> 
<dd>run self test  </dd>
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
<p>mia-cmeans</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
