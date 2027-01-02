---
title: "fst-train(1)"
name: "fst-train"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-train/"
description: "fst-train – learning transducer weights"
---

<p>fst-train – learning transducer weights</p> <h2>SYNOPSIS</h2>
<pre><code>fst-train [ options ] file [ input-file ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-t file</b></dt> 
<dd>use multiple transducers in the same way as <b>fst-infl2.</b></dd> 
<dt><b>-b</b></dt> 
<dd>This option is used for supervised training with disambiguated data.</dd> 
<dt><b>-d</b></dt> 
<dd>Disambiguate the analyses symbolically as described in the man pages of <b>fst-infl2.</b></dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>fst-train</i> is used to learn statistical weights for the transducers transitions based on training data. Training is either unsupervised (default) or supervised (option -b). <br/> In supervised mode, the input contains fully disambiguated data with the surface and the analysis form. The format restrictions are identical to those applying for lexicon entries, i.e. all operators other than the colon operator (:) are interpreted literally. <br/> In unsupervised mode, the input data consists of surface strings. The format is identical to the input format of <i>fst-infl</i> and <i>fst-infl2.</i> <br/> The transducer weights are stored in files whose names are obtained by appending <i>.prob</i> to the names of the transducer files.</p> <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-infl2, fst-compiler</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>
