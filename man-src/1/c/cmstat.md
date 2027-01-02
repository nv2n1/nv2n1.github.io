---
title: "cmstat(1)"
name: "cmstat"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmstat/"
description: "cmstat – summary statistics for a covariance model file"
---

<p>cmstat – summary statistics for a covariance model file</p>
 <h2>SYNOPSIS</h2>
<pre><code>cmstat [options] &lt;cmfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmstat</b> utility prints out a tabular file of summary statistics for each covariance model in <i>&lt;cmfile&gt;.</i></p>

<p><i>&lt;cmfile&gt;</i> may be '-' (a dash character), in which case CMs are read from a &lt;stdin&gt; pipe instead of from a file.</p>

<p>By default, <b>cmstat</b> prints general statistics of the model and the alignment it was built from, one line per model in a tabular format. The columns are:</p>

<dl> 
<dt><b>idx</b></dt> 
<dd>The index of this profile, numbering each on in the file starting from 1.  </dd> 
<dt><b>name</b></dt> 
<dd>The name of the profile.  </dd> 
<dt><b>accession</b></dt> 
<dd>The optional accession of the profile, or &quot;-&quot; if there is none.  </dd> 
<dt><b>nseq</b></dt> 
<dd>The number of sequences that the profile was estimated from.  </dd> 
<dt><b>eff_nseq</b></dt> 
<dd>The effective number of sequences that the profile was estimated from, after Infernal applied an effective sequence number calculation such as the default entropy weighting.  </dd> 
<dt><b>clen</b></dt> 
<dd>The length of the model in consensus residues (match states).  </dd> 
<dt><b>W</b></dt> 
<dd>The expected maximum length of a hit to the model.  </dd> 
<dt><b>bps</b></dt> 
<dd>The number of basepairs in the model.  </dd> 
<dt><b>bifs</b></dt> 
<dd>The number of bifurcations in the model.  </dd> 
<dt><b>model</b></dt> 
<dd>What type of model will be used by default in <b>cmsearch</b> and <b>cmscan</b> for this profile, either &quot;cm&quot; or &quot;hmm&quot;. For profiles with 0 basepairs, this will be &quot;hmm&quot; (unless the <b>--nohmmonly</b> option is used). For all other profiles, this will be &quot;cm&quot;.  </dd> 
<dt><b>rel entropy, cm:</b></dt> 
<dd>Mean relative entropy per match state, in bits. This is the expected (mean) score per consensus position. This is what the default entropy-weighting method for effective sequence number estimation focuses on, so for default Infernal, this value will often reflect the default target for entropy-weighting. If the &quot;model&quot; field for this profile is &quot;hmm&quot;, this field will be &quot;-&quot;.  </dd> 
<dt><b>rel entropy, hmm:</b></dt> 
<dd>Mean relative entropy per match state, in bits, if the CM were transformed into an HMM (information from structure is ignored). The larger the difference between the CM and HMM relative entropy, the more the model will rely on structural conservation relative sequence conservation when identifying homologs.  </dd>
</dl>
<p>If the model(s) in <i>&lt;cmfile&gt;</i> have been calibrated with <b>cmcalibrate</b> the <b>-E,</b> <b>-T,</b> and <b>-Z</b><i> &lt;n&gt;</i> options can be used to invoke an alternative output mode, reporting E-values and corresponding bit scores for a specified database size of <i>&lt;n&gt;</i> megabases (Mb). If the model(s) have been calibrated and include Rfam GA, TC, and/or NC bit score thresholds the <b>--cut_ga,</b> <b>--cut_tc,</b> and/or <b>--cut_nc</b> options can be used to display E-values that correspond to the bit score thresholds. Separate bit scores or E-values will be displayed for each of the four possible CM search algorithm and model configuration pairs: local Inside, local CYK, glocal Inside and glocal CYK.</p>

<p>For profiles with zero basepairs (those with &quot;hmm&quot; in the &quot;model&quot; field), any E-value and bit score statistics will pertain to the profile HMM filter, instead of to the CM. This is also true for all profiles if the <b>--hmmonly</b> option is used.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-E</b><i> &lt;x1&gt;</i></dt> 
<dd>Report bit scores that correspond to an E-value of <i>&lt;x1&gt;</i> in a database of <i>&lt;x&gt;</i> megabases (Mb), where <i>&lt;x&gt;</i> is 10 by default but settable with the <b>-Z</b><i> &lt;x&gt;</i> option.  </dd> 
<dt><b>-T</b><i> &lt;x1&gt;</i></dt> 
<dd>Report E-values that correspond to a bit score of <i>&lt;x1&gt;</i> in a database of <i>&lt;x&gt;</i> megabases (Mb), where <i>&lt;x&gt;</i> is 10 by default but settable with the <b>-Z</b><i> &lt;x&gt;</i> option.  </dd> 
<dt><b>-Z</b><i> &lt;x&gt;</i></dt> 
<dd>With the <b>-E,</b> <b>-T,</b> <b>--cut_ga,</b> <b>--cut_nc,</b> and <b>--cut_tc</b> options, calculate E-values as if the target database size was <i>&lt;x&gt;</i> megabases (Mb). By default, <i>&lt;x&gt;</i> is 10.  </dd> 
<dt><b>--cut_ga</b></dt> 
<dd>Report E-values that correspond to the GA (Rfam gathering threshold) bit score in a database of <i>&lt;x&gt;</i> megabases (Mb), where <i>&lt;x&gt;</i> is 10 by default but settable with the <b>-Z</b><i> &lt;x&gt;</i> option.  </dd> 
<dt><b>--cut_tc</b></dt> 
<dd>Report E-values that correspond to the TC (Rfam trusted cutoff) bit score in a database of <i>&lt;x&gt;</i> megabases (Mb), where <i>&lt;x&gt;</i> is 10 by default but settable with the <b>-Z</b><i> &lt;x&gt;</i> option.  </dd> 
<dt><b>--cut_nc</b></dt> 
<dd>Report E-values that correspond to the NC (Rfam noise cutoff) bit score in a database of <i>&lt;x&gt;</i> megabases (Mb), where <i>&lt;x&gt;</i> is 10 by default but settable with the <b>-Z</b><i> &lt;x&gt;</i> option.  </dd> 
<dt><b>--key</b><i> &lt;s&gt;</i></dt> 
<dd>Only print statistics for CM with name or accession <i>&lt;s&gt;,</i> skip all other models in <i>&lt;cmfile&gt;.</i>  </dd> 
<dt><b>--hmmonly</b></dt> 
<dd>Print statistics on the profile HMM filters for all profiles, instead of the CMs. This can be useful if you plan to use the <b>--hmmonly</b> option to <b>cmsearch</b> or <b>cmscan.</b>  </dd> 
<dt><b>--nohmmonly</b></dt> 
<dd>Always print statistics on the CM for each profile, even for those with zero basepairs.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>infernal(1)</b> for a master man page with a list of all the individual man pages for programs in the Infernal package.</p>

<p>For complete documentation, see the user guide that came with your Infernal distribution (Userguide.pdf); or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your Infernal source distribution, or see the Infernal web page (http://eddylab.org/infernal/).</p>
 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
