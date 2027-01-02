---
title: "mkbingram(1)"
name: "mkbingram"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkbingram/"
description: "mkbingram – make binary N-gram from ARPA N-gram file"
---

<p><br/> mkbingram</p> <h2>NAME</h2><p> mkbingram <br/> - make binary N-gram from ARPA N-gram file</p> <h2>SYNOPSIS</h2>
<pre><code>mkbingram [-nlr forward_ngram.arpa] [-nrl backward_ngram.arpa] [-d old_bingram_file] {output_bingram_file}</code></pre><h2>DESCRIPTION</h2>
<p><b>mkbingram</b> is a tool to convert N-gram definition file(s) in ARPA standard format to a compact Julius binary format. It will speed up the initial loading time of N-gram much faster. It can read gzipped file directly.</p>
<p>From rev.4.0, Julius can deal with forward N-gram, backward N-gram and their combinations. So, <b>mkbingram</b> now generates binary N-gram file from one of them, or combining them two to produce one binary N-gram.</p>
<p>When only a forward N-gram is specified, <b>mkbingram</b> generates binary N-gram from only the forward N-gram. When using this binary N-gram at Julius, it performs the 1st pass with the 2-gram probabilities in the N-gram, and run the 2nd pass with the given N-gram fully, with converting forward probabilities to backward probabilities by Bayes rule.</p>
<p>When only a backward N-gram is specified, <b>mkbingram</b> generates an binary N-gram file that contains only the backward N-gram. The 1st pass will use forward 2-gram probabilities that can be computed from the backward 2-gram using Bayes rule, and the 2nd pass use the given backward N-gram fully.</p>
<p>When both forward and backward N-grams are specified, the 2-gram part in the forward N-gram and all backward N-gram will be combined into single bingram file. The forward 2-gram will be applied for the 1st pass and backward N-gram for the 2nd pass. Note that both N-gram should be trained in the same corpus with same parameters (i.e. cut-off thresholds), with same vocabulary.</p>
<p>The old binary N-gram produced by <b>mkbingram</b> of version 3.x and earlier can be used in Julius-4, but you can convert the old version to the new version by specifying it as input of current <b>mkbingram</b> by option &quot;<b>-d</b>&quot;.</p>
<p>Please note that binary N-gram file converted by <b>mkbingram</b> of version 4.0 and later cannot be read by older Julius 3.x.</p> <h2>OPTIONS</h2>
<p><b> -nlr </b> <i>forward_ngram.arpa</i></p>
<p>Read in a forward (left-to-right) word N-gram file in ARPA standard format.</p>
<p><b> -nrl </b> <i>backward_ngram.arpa</i></p>
<p>Read in a backward (right-to-left) word N-gram file in ARPA standard format.</p>
<p><b> -d </b> <i>old_bingram_file</i></p>
<p>Read in a binary N-gram file.</p>
<p><b> -swap </b></p>
<p>Swap BOS word &lt;s&gt; and EOS word &lt;/s&gt; in N-gram.</p>
<p><i>output_bingram_file</i></p>
<p>binary N-gram file name to output.</p> <h2>EXAMPLES</h2>
<p>Convert a set of forward and backward N-gram in ARPA format into Julius binary form:</p>
<p>Convert a single forward 4-gram in ARPA format into a binary file:</p>
<p>Convert old binary N-gram file to current format:</p>
 <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> mkbinhmm </b>( 1 ) , <b> mkbinhmmlist </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
