---
title: "mia-2dsegmentcropbox(1)"
name: "mia-2dsegmentcropbox"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dsegmentcropbox/"
description: "mia-2dsegmentcropbox – Evaluate a crop-box around a manual segmentation."
---

<p>mia-2dsegmentcropbox – Evaluate a crop-box around a manual segmentation.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dsegmentcropbox -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dsegmentcropbox</b> This program is used on a segmentation set and evaluates a bounding box that encloses the segmentation in all slices. This bounding box is then used to crop the original images, correct the segmentation and store a new segmentation set with the cropped images. The cropped images will be of the same type as the original images. If no segmentation is given in the set, the result is undefined.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input segmentation set  </dd> 
<dt>-p --override-imagepath</dt> 
<dd>Instead of using the path of the image files as given in the segmentation set, assume the files are located in the current directory  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output segmentation set  </dd> 
<dt>-c --cropped-base=crop</dt> 
<dd>Base name for the cropped image files, the file type and numbering will be based on the input image file type and numbering.  </dd> 
<dt>-e --enlarge=5</dt> 
<dd>Enlarge the area around the obtained sbounding box by this number of pixels in each direction  </dd>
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
<p>Evaluate the optimal cropping for a segmentation set segment.set and enlarge it by 3 pixels. Store the resulting set in the file cropped.set.</p>
<p>mia-2dsegmentcropbox -i segment.set -o cropped.set -e 3</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
