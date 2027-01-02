---
title: "alimask(1)"
name: "alimask"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alimask/"
description: "alimask – calculate and add column mask to a multiple sequence alignment"
---

<p>alimask – calculate and add column mask to a multiple sequence alignment</p>
 <h2>SYNOPSIS</h2>
<pre><code>alimask [options] msafile postmsafile</code></pre><h2>DESCRIPTION</h2>
<p><b>alimask</b> is used to apply a mask line to a multiple sequence alignment, based on provided alignment or model coordinates. When <b>hmmbuild</b> receives a masked alignment as input, it produces a profile model in which the emission probabilities at masked positions are set to match the background frequency, rather than being set based on observed frequencies in the alignment. Position-specific insertion and deletion rates are not altered, even in masked regions. <b>alimask</b> autodetects input format, and produces masked alignments in Stockholm format. <i>msafile</i> may contain only one sequence alignment.</p>

<p>A common motivation for masking a region in an alignment is that the region contains a simple tandem repeat that is observed to cause an unacceptably high rate of false positive hits.</p>

<p>In the simplest case, a mask range is given in coordinates relative to the input alignment, using <b>--alirange</b><i> &lt;s&gt;</i><b>.</b> However it is more often the case that the region to be masked has been identified in coordinates relative to the profile model (e.g. based on recognizing a simple repeat pattern in false hit alignments or in the HMM logo). Not all alignment columns are converted to match state positions in the profile (see the <b>--symfrac</b> flag for <b>hmmbuild</b> for discussion), so model positions do not necessarily match up to alignment column positions. To remove the burden of converting model positions to alignment positions, <b>alimask</b> accepts the mask range input in model coordinates as well, using <b>--modelrange</b><i> &lt;s&gt;</i><b>.</b> When using this flag, <i>alimask</i> determines which alignment positions would be identified by <b>hmmbuild</b> as match states, a process that requires that all <b>hmmbuild</b> flags impacting that decision be supplied to <b>alimask</b>. It is for this reason that many of the <b>hmmbuild</b> flags are also used by <b>alimask</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Direct the summary output to file <i>&lt;f&gt;</i>, rather than to stdout.   </dd>
</dl> <h2>OPTIONS FOR SPECIFYING MASK RANGE</h2>
<p>A single mask range is given as a dash-separated pair, like <b>--modelrange 10-20</b> and multiple ranges may be submitted as a comma-separated list, <b>--modelrange 10-20,30-42</b>.</p>

<dl> 
<dt><b>--modelrange</b><i> &lt;s&gt;</i></dt> 
<dd>Supply the given range(s) in model coordinates.  </dd> 
<dt><b>--alirange</b><i> &lt;s&gt;</i></dt> 
<dd>Supply the given range(s) in alignment coordinates.  </dd> 
<dt><b>--appendmask</b></dt> 
<dd>Add to the existing mask found with the alignment. The default is to overwrite any existing mask.  </dd> 
<dt><b>--model2ali</b><i> &lt;s&gt;</i></dt> 
<dd>Print model range(s) and the corresponding alignment range(s). No masked alignment is produced. The output is a single line for each input range, of the form <pre>   i..j -&gt; m..n</pre> with i &amp; j representing model range values, and m &amp; n representing alignment range values.  </dd> 
<dt><b>--ali2model</b><i> &lt;s&gt;</i></dt> 
<dd>Print alignment range(s) and the corresponding model range(s). No masked alignment is produced. Because some alignment positions may not map to model positions, the range(s) produced will begin with the first alignment position between &lt;from&gt; and &lt;to&gt; (inclusive) that maps to a model position, and end with the final alignment position in that range that maps to a model position. The output is a single line for each input range, of the form <pre>  i..j -&gt; m..n</pre> with i &amp; j representing alignment range values, and m &amp; n representing model range values. If no alignment positions in the range &lt;from&gt;..&lt;to&gt; map to a model position, the output prints the input &lt;from&gt; and &lt;to&gt; mapping to nothing, with the format: <pre> i..j  -&gt;   -..-  (no map) .</pre>   </dd>
</dl> <h2>OPTIONS FOR SPECIFYING THE ALPHABET</h2>
<dl> 
<dt><b>--amino</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are protein, bypassing alphabet autodetection.  </dd> 
<dt><b>--dna</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are DNA, bypassing alphabet autodetection.  </dd> 
<dt><b>--rna</b></dt> 
<dd>Assert that sequences in <i>msafile</i> are RNA, bypassing alphabet autodetection.    </dd>
</dl> <h2>OPTIONS CONTROLLING PROFILE CONSTRUCTION</h2>
<p>These options control how consensus columns are defined in an alignment.</p>

<dl> 
<dt><b>--fast</b></dt> 
<dd>Define consensus columns as those that have a fraction &gt;= <b>symfrac</b> of residues as opposed to gaps. (See below for the <b>--symfrac</b> option.) This is the default.  </dd> 
<dt><b>--hand</b></dt> 
<dd>Define consensus columns in next profile using reference annotation to the multiple alignment. This allows you to define any consensus columns you like.  </dd> 
<dt><b>--symfrac</b><i> &lt;x&gt;</i></dt> 
<dd>Define the residue fraction threshold necessary to define a consensus column when using the <b>--fast</b> option. The default is 0.5. The symbol fraction in each column is calculated after taking relative sequence weighting into account, and ignoring gap characters corresponding to ends of sequence fragments (as opposed to internal insertions/deletions). Setting this to 0.0 means that every alignment column will be assigned as consensus, which may be useful in some cases. Setting it to 1.0 means that only columns that include 0 gaps (internal insertions/deletions) will be assigned as consensus.  </dd> 
<dt><b>--fragthresh</b><i> &lt;x&gt;</i></dt> 
<dd>We only want to count terminal gaps as deletions if the aligned sequence is known to be full-length, not if it is a fragment (for instance, because only part of it was sequenced). HMMER uses a simple rule to infer fragments: if the sequence length L is less than or equal to a fraction <i>&lt;x&gt;</i> times the alignment length in columns, then the sequence is handled as a fragment. The default is 0.5. Setting <b>--fragthresh 0</b> will define no (nonempty) sequence as a fragment; you might want to do this if you know you've got a carefully curated alignment of full-length sequences. Setting <b>--fragthresh 1</b> will define all sequences as fragments; you might want to do this if you know your alignment is entirely composed of fragments, such as translated short reads in metagenomic shotgun data.   </dd>
</dl> <h2>OPTIONS CONTROLLING RELATIVE WEIGHTS</h2>
<p>HMMER uses an ad hoc sequence weighting algorithm to downweight closely related sequences and upweight distantly related ones. This has the effect of making models less biased by uneven phylogenetic representation. For example, two identical sequences would typically each receive half the weight that one sequence would. These options control which algorithm gets used.</p>

<dl> 
<dt><b>--wpb</b></dt> 
<dd>Use the Henikoff position-based sequence weighting scheme [Henikoff and Henikoff, J. Mol. Biol. 243:574, 1994]. This is the default.  </dd> 
<dt><b>--wgsc</b></dt> 
<dd>Use the Gerstein/Sonnhammer/Chothia weighting algorithm [Gerstein et al, J. Mol. Biol. 235:1067, 1994].  </dd> 
<dt><b>--wblosum</b></dt> 
<dd>Use the same clustering scheme that was used to weight data in calculating BLOSUM substitution matrices [Henikoff and Henikoff, Proc. Natl. Acad. Sci 89:10915, 1992]. Sequences are single-linkage clustered at an identity threshold (default 0.62; see <b>--wid</b>) and within each cluster of c sequences, each sequence gets relative weight 1/c.  </dd> 
<dt><b>--wnone</b></dt> 
<dd>No relative weights. All sequences are assigned uniform weight.  </dd> 
<dt><b>--wid</b><i> &lt;x&gt;</i></dt> 
<dd>Sets the identity threshold used by single-linkage clustering when using <b>--wblosum</b>. Invalid with any other weighting scheme. Default is 0.62.      </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Assert that input <i>msafile</i> is in alignment format <i>&lt;s&gt;</i>, bypassing format autodetection. Common choices for <i>&lt;s&gt;</i> include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. For more information, and for codes for some less common formats, see main documentation. The string <i>&lt;s&gt;</i> is case-insensitive (<b>a2m</b> or <b>A2M</b> both work).   </dd> 
<dt><b>--outformat</b><i> &lt;s&gt;</i></dt> 
<dd>Write the output <i>postmsafile</i> in alignment format <i>&lt;s&gt;</i>. Common choices for <i>&lt;s&gt;</i> include: <b>stockholm</b>, <b>a2m</b>, <b>afa</b>, <b>psiblast</b>, <b>clustal</b>, <b>phylip</b>. The string <i>&lt;s&gt;</i> is case-insensitive (<b>a2m</b> or <b>A2M</b> both work). Default is <b>stockholm</b>.   </dd> 
<dt><b>--seed</b><i> &lt;n&gt;</i></dt> 
<dd>Seed the random number generator with <i>&lt;n&gt;</i>, an integer &gt;= 0. If <i>&lt;n&gt;</i> is nonzero, any stochastic simulations will be reproducible; the same command will give the same results. If <i>&lt;n&gt;</i> is 0, the random number generator is seeded arbitrarily, and stochastic simulations will vary from run to run of the same command. The default seed is 42.    </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
