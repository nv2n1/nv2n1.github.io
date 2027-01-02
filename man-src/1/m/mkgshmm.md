---
title: "mkgshmm(1)"
name: "mkgshmm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkgshmm/"
description: "mkgshmm – convert monophone HMM to GS HMM for Julius"
---

<p><br/> mkgshmm</p> <h2>NAME</h2><p> mkgshmm <br/> - convert monophone HMM to GS HMM for Julius</p> <h2>SYNOPSIS</h2>
<pre><code>mkgshmm {monophone_hmmdefs}
&gt;
{outputfile}</code></pre><h2>DESCRIPTION</h2>
<p>mkgshmm converts monophone HMM definition file in HTK format into a special format for Gaussian Mixture Selection (GMS) in Julius.</p>
<p>GMS is an algorithm to reduce the amount of acoustic computation with triphone HMM, by pre-selection of promising gaussian mixtures using likelihoods of corresponding monophone mixtures.</p> <h2>EXAMPLES</h2>
<p>(1) Prepare a monophone model which was trained by the same corpus as target triphone model.</p>
<p>(2) Convert the monophone model using mkgshmm.</p>
<p>(3) Specify the output file in Julius with option &quot;-gshmm&quot;</p>
 <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
