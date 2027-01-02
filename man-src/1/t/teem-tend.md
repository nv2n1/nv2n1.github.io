---
title: "teem-tend(1)"
name: "teem-tend"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teem-tend/"
description: "teem-tend – Diffusion Image Processing and Analysis"
---

<p>teem-tend – Diffusion Image Processing and Analysis</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>&quot;tend&quot; is a command-line interface to much of the functionality in &quot;ten&quot;,</dd> 
 
<dd>a C library for diffusion image processing. Ten is one library in the &quot;Teem&quot; collection of libraries. More information about Teem is at &lt;http://teem.sourceforge.net&gt;.</dd> 
 
<dd>Users are strongly encouraged to join the teem-users mailing list:</dd> 
 
<dd>&lt;http://lists.sourceforge.net/lists/listinfo/teem-users&gt;. This is the primary forum for feedback, questions, and feature requests.</dd> 
 
<dd>Like &quot;unu&quot;, another Teem command-line binary, it is often useful to chain</dd> 
 
<dd>together invocations of tend with pipes, as in the following, which estimates tensors from DWIs, takes a slice of the tensor volume, computes the standard RGB colormap of the principal eigenvector, and then quantizes it to an 8-bit PNG:</dd> 
 
<dd>tend estim <b>-i</b> dwi.nhdr <b>-B</b> kvp <b>-knownB0</b> true \</dd> 
 
<dd>| tend slice <b>-a</b> 2 <b>-p</b> 30 \ | tend evecrgb <b>-c</b> 0 <b>-a</b> cl2 <b>-gam</b> 1.2 \ | unu quantize <b>-b</b> 8 <b>-min</b> 0 <b>-max</b> 1 <b>-o</b> z30-rgb.png</dd> 
 
<dd>If tend repeatedly proves itself useful for your research, an</dd> 
 
<dd>acknowledgment to that effect in your publication would be greatly appreciated, such as (for LaTeX): &quot;Dataset processing performed with the {\tt tend} tool part of the {\tt Teem} toolkit available at {\tt $&lt;$http://teem.sf.net$&gt;$}&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Teem</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teem-tend</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teem-tend</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
