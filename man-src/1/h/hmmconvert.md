---
title: "hmmconvert(1)"
name: "hmmconvert"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmconvert/"
description: "hmmconvert – convert profile file to various formats"
---

<p>hmmconvert – convert profile file to various formats</p>

 <h2>SYNOPSIS</h2>
<pre><code>hmmconvert [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hmmconvert</b> utility converts an input profile file to different HMMER formats.</p>

<p>By default, the input profile can be in any HMMER format, including old/obsolete formats from HMMER2, ASCII or binary; the output profile is a current HMMER3 ASCII format.</p>

<p><i>hmmfile</i> may be '-' (dash), which means reading this input from stdin rather than a file.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-a</b></dt> 
<dd>Output profiles in ASCII text format. This is the default.  </dd> 
<dt><b>-b</b></dt> 
<dd>Output profiles in binary format.  </dd> 
<dt><b>-2</b></dt> 
<dd>Output in legacy HMMER2 ASCII text format, in ls (glocal) mode. This allows HMMER3 models to be converted back to a close approximation of HMMER2, for comparative studies.  </dd> 
<dt><b>--outfmt</b><i> &lt;s&gt;</i></dt> 
<dd>Output in a HMMER3 ASCII text format other then the most current one. Valid choices for <i>&lt;s&gt;</i> are <b>3/a</b> through <b>3/f</b>. The current format is <b>3/f</b>, and this is the default. The format <b>3/b</b> was used in the official HMMER3 release, and the others were used in the various testing versions.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>

<p>&quot;</p>
