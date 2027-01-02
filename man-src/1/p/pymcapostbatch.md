---
title: "pymcapostbatch(1)"
name: "pymcapostbatch"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pymcapostbatch/"
description: "pymcapostbatch – PyMca batch result analysis application"
---

<p>pymcapostbatch – PyMca batch result analysis application</p>
 <h2>SYNOPSIS</h2>
<pre><code>pymcapostbatch [FILE1] [FILE2] ...</code></pre><h2>DESCRIPTION</h2>
<p>Start the graphical user interface of the PyMca X-Ray Fluorescence Toolkit image correlation tool.</p>
<p>This tool is automatically launched by the PyMca X-ray fluorescence toolkit after a batch analysis.</p>
<p>It allows one to superpose up to three images in RED, GREEN and BLUE in order to investigate correlations among them. All the images have to be of the same dimension.</p>
<p>The program builds a table with all the input images but only three of them can be superposed at the same time.</p>
<p>This program also offers the possibility to perform mathematical operations among the images and simple multivariate analysis.</p>

 <h2>EXAMPLES</h2>
<p><b>pymcapostbatch</b></p>
<p>Start the program with a file browser to select the input files.</p>
<p><b>pymcapostbatch file1.tif file2.tif file3.tif file4.tif</b></p>
<p>Tries to open the files named file1.tif, file2.tif, file3.tif and file4.tif.</p>
 <h2>SEE ALSO</h2>
<p>ImageJ</p>
