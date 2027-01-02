---
title: "teem-unu(1)"
name: "teem-unu"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-unu/"
description: "teem-unu – Utah Nrrd Utilities command-line interface"
---

<p>teem-unu – Utah Nrrd Utilities command-line interface</p> <h2>DESCRIPTION</h2>
<p>&quot;teem-unu&quot; is a command-line interface to much of the functionality in &quot;nrrd&quot;,</p>
<dl> 
 
<dd>a C library for raster data processing. Nrrd is one library in the &quot;Teem&quot; collection of libraries. More information about Teem is at &lt;http://teem.sf.net&gt;.</dd> 
 
<dd>Users are strongly encouraged to join the teem-users mailing list:</dd> 
 
<dd>&lt;http://lists.sourceforge.net/lists/listinfo/teem-users&gt;. This is the primary forum for feedback, questions, and feature requests.</dd> 
 
<dd>The utility of unu is mainly as a pre-processing tool for getting data</dd> 
 
<dd>into a type, encoding, format, or dimensions best suited for some visualization or rendering task. Also, slices and projections are effective ways to visually inspect the contents of a dataset. Especially useful commands include make, resample, crop, slice, project, histo, dhisto, quantize, and save. Full documentation for each command is shown by typing the command alone, e.g., &quot;unu make&quot;. Unu can process CT and MRI volume datasets, grayscale and color images, time-varying volumes of vector fields (5-D arrays), and more. Currently supported formats are plain text files (2-D float arrays), NRRD, VTK structured points, and PNG and PNM images. &quot;unu make <b>-bs</b> <b>-1</b>&quot; can read from DICOM files. &quot;unu save&quot; can generate EPS files. Supported encodings are raw, ascii, hex, gzip, and bzip2.</dd> 
 
<dd>Much of the functionality of unu derives from chaining multiple</dd> 
 
<dd>invocations together with pipes (&quot;|&quot;), minimizing the need to save out intermediate files. For example, if &quot;data.raw.gz&quot; is a gzip'ed 256 x 256 x 80 volume of raw floats written from a PC, then the following will save to &quot;zsum.png&quot; a histogram equalized summation projection along the slowest axis:</dd> 
 
<dd>unu make <b>-i</b> data.raw.gz <b>-t</b> float <b>-s</b> 256 256 80 <b>-e</b> gzip <b>-en</b> little \</dd> 
 
<dd>| unu project <b>-a</b> 2 <b>-m</b> sum \ | unu heq <b>-b</b> 2000 <b>-s</b> 1 \ | unu quantize <b>-b</b> 8 <b>-o</b> zsum.png</dd> 
 
<dd>If unu or nrrd repeatedly proves itself useful for your research, an</dd> 
 
<dd>acknowledgment to that effect in your publication would be greatly appreciated, such as (for LaTeX): &quot;Dataset processing performed with the {\tt unu} tool (or the {\tt nrrd} library), part of the {\tt Teem} toolkit available at {\tt $&lt;$http://teem.sf.net$&gt;$}&quot;</dd> 
 
<dd>Formats available: nrrd pnm png vtk text eps Nrrd data encodings available: raw ascii hex gz bz2</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>teem-unu</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teem-unu</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teem-unu</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
