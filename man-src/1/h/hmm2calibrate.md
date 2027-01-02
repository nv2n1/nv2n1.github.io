---
title: "hmm2calibrate(1)"
name: "hmm2calibrate"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm2calibrate/"
description: "hmm2calibrate reads an HMM file from hmmfile, scores a large number of synthesized random sequences with it, fits an extreme value distribution (EVD) to the histogram of those..."
---

<dl> 
<dt>hmm2calibrate - calibrate HMM search statistics</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hmm2calibrate [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hmm2calibrate</b> reads an HMM file from <i>hmmfile,</i> scores a large number of synthesized random sequences with it, fits an extreme value distribution (EVD) to the histogram of those scores, and re-saves <i>hmmfile</i> now including the EVD parameters.</p>

<p><b>hmm2calibrate</b> may take several minutes (or longer) to run. While it is running, a temporary file called <i>hmmfile.xxx</i> is generated in your working directory. If you abort <b>hmm2calibrate</b> prematurely (ctrl-C, for instance), your original <i>hmmfile</i> will be untouched, and you should delete the <i>hmmfile.xxx</i> temporary file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--cpu</b><i> &lt;n&gt;</i></dt> 
<dd>Sets the maximum number of CPUs that the program will run on. The default is to use all CPUs in the machine. Overrides the HMMER_NCPU environment variable. Only affects threaded versions of HMMER (the default on most systems).  </dd> 
<dt><b>--fixed</b><i> &lt;n&gt;</i></dt> 
<dd>Fix the length of the random sequences to <i>&lt;n&gt;,</i> where <i>&lt;n&gt;</i> is a positive (and reasonably sized) integer. The default is instead to generate sequences with a variety of different lengths, controlled by a Gaussian (normal) distribution.  </dd> 
<dt><b>--histfile</b><i> &lt;f&gt;</i></dt> 
<dd>Save a histogram of the scores and the fitted theoretical curve to file <i>&lt;f&gt;.</i>  </dd> 
<dt><b>--mean</b><i> &lt;x&gt;</i></dt> 
<dd>Set the mean length of the synthetic sequences to <i>&lt;x&gt;,</i> where <i>&lt;x&gt;</i> is a positive real number. The default is 350.  </dd> 
<dt><b>--num</b><i> &lt;n&gt;</i></dt> 
<dd>Set the number of synthetic sequences to <i>&lt;n&gt;,</i> where <i>&lt;n&gt;</i> is a positive integer. If <i>&lt;n&gt; is less than about 1000, the fit to the EVD may fail.</i> Higher numbers of <i>&lt;n&gt;</i> will give better determined EVD parameters. The default is 5000; it was empirically chosen as a tradeoff between accuracy and computation time.  </dd> 
<dt><b>--pvm</b></dt> 
<dd>Run on a Parallel Virtual Machine (PVM). The PVM must already be running. The client program <b>hmm2calibrate-pvm</b> must be installed on all the PVM nodes. Optional PVM support must have been compiled into HMMER.  </dd> 
<dt><b>--sd</b><i> &lt;x&gt;</i></dt> 
<dd>Set the standard deviation of the synthetic sequence length distribution to <i>&lt;x&gt;,</i> where <i>&lt;x&gt;</i> is a positive real number. The default is 350. Note that the Gaussian is left-truncated so that no sequences have lengths &lt;= 0.  </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Set the random seed to <i>&lt;n&gt;,</i> where <i>&lt;n&gt;</i> is a positive integer. The default is to use <b>time()</b> to generate a different seed for each run, which means that two different runs of <b>hmm2calibrate</b> on the same HMM will give slightly different results. You can use this option to generate reproducible results for different <b>hmm2calibrate</b> runs on the same HMM.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>Master man page, with full list of and guide to the individual man pages: see <b>hmmer2(1).</b></p>
<p>For complete documentation, see the user guide (ftp://selab.janelia.org/pub/software/hmmer/2.3.2/Userguide.pdf); or see the HMMER web page, http://hmmer.janelia.org/.</p>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 1992-2003 HHMI/Washington University School of Medicine.
Freely distributed under the GNU General Public License (GPL).</pre>
<p>See the file COPYING in your distribution for details on redistribution conditions.</p>
 <h2>AUTHOR</h2>
<pre>Sean Eddy
HHMI/Dept. of Genetics
Washington Univ. School of Medicine
4566 Scott Ave.
St Louis, MO 63110 USA
http://www.genetics.wustl.edu/eddy/</pre>
