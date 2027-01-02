---
title: "mia-2dsegseriesstats(1)"
name: "mia-2dsegseriesstats"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dsegseriesstats/"
description: "mia-2dsegseriesstats – Evaluate time-intensity curves in masked regions of image series."
---

<p>mia-2dsegseriesstats – Evaluate time-intensity curves in masked regions of image series.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dsegseriesstats -o &lt;original&gt; -g &lt;registered&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dsegseriesstats</b> This program is used evaluate various time-intensity curves over a series of images given by a segmentation set. Specifically, the program is tailored to evaluate average intensities and variations of sections the left ventricle myocardium. The segmentation set must contain the segmentations for all slices that will be accessed during evaluation.</p> <h2>OPTIONS</h2> <dl> 
<dt>-o --original=(input, required); string</dt> 
<dd>original segmentation set  </dd> 
<dt>-g --registered=(input, required); string</dt> 
<dd>registered segmentation set  </dd> 
<dt>-k --skip=2</dt> 
<dd>images to skip at the begin of the series, if (k &lt; 0) use RV peak of the registered set if set  </dd> 
<dt>-r --reference=-1</dt> 
<dd>reference frame for automatic curve extraction. Negative values can be used to indicate specific values (if given in the segmentation set): <br/> -3: Middle of the series <br/> -2: prefererred reference <br/> -1: LV peak <br/> if any of the above is not available or the value is &lt; -3, use the last frame of the series.  </dd> 
<dt>-c --curves=(output); string</dt> 
<dd>region average value curves, The output files each comprises a table in plain-text format that contains three columns for each section of the LV myocardium: The first column contains the values obtained by using the original segmentation of the reference on all images of the original series, the second column contains the values obtained by the registered segmentation of the reference on all images of the registered series, and the third column contains the values obtained by using the segmentations of each slice on the original images.  </dd> 
<dt>-v --varcurves=(output); string</dt> 
<dd>region variation values, same formt as described above.  </dd> 
<dt>-n --nsections=0</dt> 
<dd>number of sections to use, 0=use as segmented, otherwise Otherwise, the LV myocardium is divided into n sections that enclose equal angles starting at the right ventricle insertion point moving clock-wise using the LV center as angular point.  </dd>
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
<p>Evaluate the two curve typed for 12 sections from segemntation sets orig.set and reg.set skipping the first 2 frames. The output will be written to curves.txt and varcurves.txt respectively.</p>
<p>mia-2dsegseriesstats -i org.set -g reg.set -c curves.txt -v varcurves.txt -n 12 -k 2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
