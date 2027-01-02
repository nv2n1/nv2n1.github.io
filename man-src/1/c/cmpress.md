---
title: "cmpress(1)"
name: "cmpress"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmpress/"
description: "cmpress – prepare a covariance model database for cmscan"
---

<p>cmpress – prepare a covariance model database for cmscan</p>
 <h2>SYNOPSIS</h2>
<pre><code>cmpress [options] &lt;cmfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Starting from a CM database <i>&lt;cmfile&gt;</i> in standard Infernal-1.1 format, construct binary compressed datafiles for <b>cmscan.</b> The <i>cmpress</i> step is required for <b>cmscan</b> to work.</p>

<p>The <i>&lt;cmfile&gt;</i> must be have already been calibrated with <b>cmcalibrate</b> for <b>cmpress</b> to work.</p>

<p>Four files are created: <i>&lt;cmfile&gt;.i1m,</i> <i>&lt;cmfile&gt;.i1i,</i> <i>&lt;cmfile&gt;.i1f,</i> and <i>&lt;cmfile&gt;.i1p.</i> The <i>&lt;cmfile&gt;.i1m</i> file contains the covariance models, associated filter p7 profile HMMs and their annotation in a binary format. The <i>&lt;cmfile&gt;.i1i</i> file is an SSI index for the <i>&lt;cmfile&gt;.i1m</i> file. The <i>&lt;cmfile&gt;.i1f</i> file contains precomputed data structures for the fast heuristic filter (the SSV filter) for the filter p7 profile HMMs in <i>&lt;cmfile&gt;.</i> The <i>&lt;cmfile&gt;.i1p</i> file contains precomputed data structures for the rest of each profile filter p7 HMM.</p>

<p><i>&lt;cmfile&gt;</i> may not be '-' (dash); running <b>cmpress</b> on a standard input stream rather than a file is not allowed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-F</b></dt> 
<dd>Force; overwrites any previous cmpress'ed datafiles. The default is to bitch about any existing files and ask you to delete them first.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>infernal(1)</b> for a master man page with a list of all the individual man pages for programs in the Infernal package.</p>

<p>For complete documentation, see the user guide that came with your Infernal distribution (Userguide.pdf); or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your Infernal source distribution, or see the Infernal web page (http://eddylab.org/infernal/).</p>
 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
