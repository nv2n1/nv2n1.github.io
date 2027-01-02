---
title: "hmmemit(1)"
name: "hmmemit"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmemit/"
description: "hmmemit – sample sequences from a profile"
---

<p>hmmemit – sample sequences from a profile</p>
 <h2>SYNOPSIS</h2>
<pre><code>hmmemit [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hmmemit</b> program samples (emits) sequences from the profile HMM(s) in <i>hmmfile</i>, and writes them to output. Sampling sequences may be useful for a variety of purposes, including creating synthetic true positives for benchmarks or tests.</p>

<p>The default is to sample one unaligned sequence from the core probability model, which means that each sequence consists of one full-length domain. Alternatively, with the <b>-c</b> option, you can emit a simple majority-rule consensus sequence; or with the <b>-a</b> option, you can emit an alignment (in which case, you probably also want to set <b>-N</b> to something other than its default of 1 sequence per model).</p>

<p>As another option, with the <b>-p</b> option you can sample a sequence from a fully configured HMMER search profile. This means sampling a `homologous sequence' by HMMER's definition, including nonhomologous flanking sequences, local alignments, and multiple domains per sequence, depending on the length model and alignment mode chosen for the profile.</p>

<p>The <i>hmmfile</i> may contain a library of HMMs, in which case each HMM will be used in turn.</p>

<p><i>hmmfile</i> may be '-' (dash), which means reading this input from stdin rather than a file.</p>

 <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.   </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the output sequences to file <i>&lt;f&gt;</i>, rather than to stdout.  </dd> 
<dt><b>-N</b><i> &lt;n&gt;</i></dt> 
<dd>Sample <i>&lt;n&gt;</i> sequences per model, rather than just one.    </dd>
</dl> <h2>OPTIONS CONTROLLING WHAT TO EMIT</h2>
<p>The default is to sample <b>N</b> sequences from the core model. Alternatively, you may choose one (and only one) of the following alternatives.</p>

<dl> 
<dt><b>-a</b></dt> 
<dd>Emit an alignment for each HMM in the <i>hmmfile</i> rather than sampling unaligned sequences one at a time.  </dd> 
<dt><b>-c</b></dt> 
<dd>Emit a plurality-rule consensus sequence, instead of sampling a sequence from the profile HMM's probability distribution. The consensus sequence is formed by selecting the maximum probability residue at each match state.  </dd> 
<dt><b>-C</b></dt> 
<dd>Emit a fancier plurality-rule consensus sequence than the <b>-c</b> option. If the maximum probability residue has p &lt; <b>minl</b> show it as a lower case 'any' residue (n or x); if p &gt;= <b>minl</b> and &lt; <b>minu</b> show it as a lower case residue; and if p &gt;= <b>minu</b> show it as an upper case residue. The default settings of <b>minu</b> and <b>minl</b> are both 0.0, which means <b>-C</b> gives the same output as <b>-c</b> unless you also set <b>minu</b> and <b>minl</b> to what you want.  </dd> 
<dt><b>-p</b></dt> 
<dd>Sample unaligned sequences from the implicit search profile, not from the core model. The core model consists only of the homologous states (between the begin and end states of a HMMER Plan7 model). The profile includes the nonhomologous N, C, and J states, local/glocal and uni/multihit algorithm configuration, and the target length model. Therefore sequences sampled from a profile may include nonhomologous as well as homologous sequences, and may contain more than one homologous sequence segment. By default, the profile is in multihit local mode, and the target sequence length is configured for L=400.     </dd>
</dl> <h2>OPTIONS CONTROLLING EMISSION FROM PROFILES</h2>
<p>These options require that you have set the <b>-p</b> option.</p>

<dl> 
<dt><b>-L</b><i> &lt;n&gt;</i></dt> 
<dd>Configure the profile's target sequence length model to generate a mean length of approximately &lt;n&gt; rather than the default of 400.  </dd> 
<dt><b>--local</b></dt> 
<dd>Configure the profile for multihit local alignment.  </dd> 
<dt><b>--unilocal</b></dt> 
<dd>Configure the profile for unihit local alignment (Smith/Waterman).  </dd> 
<dt><b>--glocal</b></dt> 
<dd>Configure the profile for multihit glocal alignment.  </dd> 
<dt><b>--uniglocal</b></dt> 
<dd>Configure the profile for unihit glocal alignment.   </dd>
</dl> <h2>OPTIONS CONTROLLING FANCY CONSENSUS EMISSION</h2>
<p>These options require that you have set the <b>-C</b> option.</p>

<dl> 
<dt><b>--minl</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the <b>minl</b> threshold for showing weakly conserved residues as lower case. (0 &lt;= x &lt;= 1)  </dd> 
<dt><b>--minu</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the <b>minu</b> threshold for showing strongly conserved residues as upper case. (0 &lt;= x &lt;= 1)    </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Seed the random number generator with <i>&lt;n&gt;</i>, an integer &gt;= 0. If <i>&lt;n&gt;</i> is nonzero, any stochastic simulations will be reproducible; the same command will give the same results. If <i>&lt;n&gt;</i> is 0, the random number generator is seeded arbitrarily, and stochastic simulations will vary from run to run of the same command. The default is 0: use an arbitrary seed, so different <b>hmmemit</b> runs will generate different samples.      </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
