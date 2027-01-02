---
title: "mia-2dmyocard-icaseries(1)"
name: "mia-2dmyocard-icaseries"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dmyocard-icaseries/"
description: "mia-2dmyocard-icaseries – Run an ICA analysis on a series of 2D images"
---

<p>mia-2dmyocard-icaseries – Run an ICA analysis on a series of 2D images</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dmyocard-icaseries -i &lt;in-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dmyocard-icaseries</b> This program is used to run a ICA on a series of myocardial perfusion images given in a segmentation set in order to create sythetic references that can be used for motion correction by image registration. If the aim is to run a full motion compensation then it is better run mia-2dmyoica-nonrigid, since this program is essentially the same without the registration bits.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input perfusion data set  </dd> 
<dt>-r --references=(output); string</dt> 
<dd>File name base for the reference images. Image type and numbering scheme are taken from the input images.  </dd> 
<dt>-c --save-cropped=(output); string</dt> 
<dd>save cropped set of the original set to this file, the image files will use the stem of the name as file name base  </dd> 
<dt> --save-feature=(output); string</dt> 
<dd>save the features images resulting from the ICA and some intermediate images used for the RV-LV segmentation with the given file name base to PNG files. Also save the coefficients of the initial best and the final IC mixing matrix.  </dd>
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
</dl> <h3>ICA</h3> <dl> 
<dt> --fastica=internal</dt> 
<dd>FastICA implementationto be used <br/> For supported plugins see PLUGINS:fastica/implementation</dd> 
<dt>-C --components=0</dt> 
<dd>ICA components 0 = automatic estimation  </dd> 
<dt> --normalize</dt> 
<dd>normalized ICs  </dd> 
<dt> --no-meanstrip</dt> 
<dd>don't strip the mean from the mixing curves  </dd> 
<dt>-s --segscale=1.4</dt> 
<dd>segment and scale the crop box around the LV (0=no segmentation)  </dd> 
<dt>-k --skip=0</dt> 
<dd>skip images at the beginning of the series as they are of other modalities  </dd> 
<dt>-m --max-ica-iter=400</dt> 
<dd>maximum number of iterations in ICA  </dd> 
<dt>-E --segmethod=features</dt> 
<dd>Segmentation method  </dd>
</dl>
<p><i>delta-feature</i> ‐ difference of the feature images</p>
<p><i>delta-peak</i> ‐ difference of the peak enhancement images</p>
<p><i>features</i> ‐ feature images</p> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>PLUGINS: fastica/implementation</h2>
<dl> 
<dt><b>internal</b></dt> 
<dd>This is the MIA implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>itpp</b></dt> 
<dd>This is the IT++ implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p> <h2>EXAMPLE</h2>
<p>Evaluate the synthetic references from set segment.set and save them to refXXXX.??? by using five independent components, and skipping 2 images. Per default a bounding box around the LV will be segmented and scaled by 1.4 and the cropped images will be saved to cropXXXX.??? and a segmentation set cropped.set is created. The image file type ??? is deducted from the input images in segment.set.</p>
<p>mia-2dmyocard-icaseries -i segment.set -r ref -o ref -k 2 -C 5</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
