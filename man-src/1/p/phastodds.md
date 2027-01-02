---
title: "phastOdds(1)"
name: "phastodds"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phastodds/"
description: "phastOdds – Compute log-odds scores based on two phylogenetic models or phylo-HMMs,"
---

<p>phastOdds – Compute log-odds scores based on two phylogenetic models or phylo-HMMs,</p> <h2>DESCRIPTION</h2>
<p>Compute log-odds scores based on two phylogenetic models or phylo-HMMs, one for features of interest (e.g., coding exons, conserved regions) and one for background. Will either (1) compute a score for each feature in an input set, and output the same set of features with scores; or (2) output a separate score for each position in fixed-step WIG format (http://genome.ucsc.edu/goldenPath/help/wiggle.html); or (3) compute scores in a sliding window of designated size, and output a three-column file, with the index of the center of each window followed by the score for that window on the positive strand, then the score for that window on the negative strand. The default is to assume a reference sequence alignment, with the reference sequence appearing first; feature coordinates are assumed to be defined with respect to the reference sequence (see <b>--refidx</b>).</p> <h2>SYNOPSIS</h2>
<p>phastOdds [OPTIONS] --background-mods &lt;bmods&gt; [--background-hmm &lt;bhmm&gt;] --feature-mods &lt;fmods&gt; [--feature-hmm &lt;fhmm&gt;] ( --features &lt;feats&gt; | --window &lt;size&gt; ) &lt;alignment&gt;</p><p>Arguments &lt;bmods&gt; and &lt;fmods&gt; should be comma-delimited lists of phylogenetic models in .mod format (as produced by phyloFit), &lt;feats&gt; may be in GFF, BED, or genepred format, and &lt;alignment&gt; may be in FASTA format or an alternative format specified by --msa-format. HMM files should be in the format used by exoniphy.</p><h2>EXAMPLE</h2>
<p>(See below for more details on options)</p>
<p>1. Compute conservation scores for features in a GFF file, based on a</p>
<p>model for conserved sites (conserved.mod) vs. a model of neutral evolution (neutral.mod). (These models may be estimated with phyloFit or phastCons.)</p>
<dl> 
 
<dd>phastOdds <b>--background-mods</b> neutral.mod <b>--feature-mods</b> conserved.mod <b>--features</b> features.gff alignment.fa &gt; scores.gff</dd>
</dl>
<p>Features could alternatively be specified in BED or genepred format (format will be auto-recognized). The program can be made to produce BED-formatted output with <b>--output-bed</b>.</p>
<p>2. Compute conservation scores in a sliding window of size 100.</p>
<dl> 
 
<dd>phastOdds <b>--background-mods</b> neutral.mod <b>--feature-mods</b> conserved.mod <b>--window</b> 100 alignment.fa &gt; scores.dat</dd>
</dl>
<p>(Window is advanced one site at a time. Window boundaries are defined in the coordinate frame of the multiple alignment, but center coordinates are converted to the frame of the reference sequence as they are output.)</p>
<p>3. Compute a &quot;coding potential&quot; score for features in a BED file, based on a phylo-HMM for coding regions versus a phylo-HMM for noncoding DNA, with states for conserved and nonconserved sequences.</p>
<dl> 
 
<dd>phastOdds <b>--background-mods</b> codon1.mod,codon2.mod,codon3.mod <b>--background-hmm</b> coding.hmm <b>--feature-mods</b> neutral.mod,conserved-noncoding.mod <b>--feature-hmm</b> noncoding.hmm <b>--features</b> features.bed <b>--output-bed</b> alignment.fa &gt; scores.bed</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--background-mods</b>, <b>-b</b> &lt;backgd_mods&gt;</p>
<dl> 
 
<dd>(Required) Comma-delimited list of tree model (*.mod) files for background. If used with <b>--background-hmm</b>, order of models must correspond to order of states in HMM.</dd>
</dl>
<p><b>--background-hmm</b>, <b>-B</b> &lt;backgd.hmm&gt;</p>
<dl> 
<dt>HMM for background.</dt> 
<dd>If there is only one backgound tree</dd>
<dd>model, a trivial (single-state) HMM will be assumed.</dd></dl>
<p><b>--feature-mods</b>, <b>-f</b> &lt;feat_mods&gt; (Required) Comma-delimited list of tree model (*.mod) files for features. If used with <b>--feature-hmm</b>, order of models must correspond to order of states in HMM.</p>
<p><b>--feature-hmm</b>, <b>-F</b> &lt;feat.hmm&gt; HMM for features. If there is only one tree model for features, a trivial (single-state) HMM will be assumed.</p>
<p><b>--features</b>, <b>-g</b> &lt;feats.gff&gt;</p>
<dl> 
 
<dd>(Required unless <b>-w</b> or <b>-y</b>) File defining features to be scored (GFF, BED, or genepred).</dd>
</dl>
<p><b>--window</b>, <b>-w</b> &lt;size&gt; (Can be used instead of <b>-g</b> or <b>-y</b>) Compute scores in a sliding window of the specified size.</p>
<p><b>--base-by-base</b>, <b>-y</b></p>
<dl> 
 
<dd>(Can be used instead of <b>-g</b> or <b>-y</b>) Output base-by-base scores, in the coordinate frame of the reference sequence (or of the sequence specified by <b>--refidx</b>). Output is in fixed-step WIG format (http://genome.ucsc.edu/goldenPath/help/wiggle.html). This option can only be used with individual phylogenetic models, not with sets of models and a (nontrivial) HMM.</dd>
</dl>
<p><b>--window-wig</b>, <b>-W</b> &lt;size&gt;</p>
<dl> 
 
<dd>(Can be used instead of <b>-g</b> or <b>-y</b>) Like <b>--window</b> but outputs scores in fixed-step WIG format, as with <b>--base-by-base</b>. Scores for the positive strand only are output.</dd>
</dl>
<p><b>--msa-format</b>, <b>-i</b> &lt;type&gt;</p>
<dl> 
<dt>Input format for alignment.</dt> 
<dd>May be FASTA, PHYLIP, MPM, SS, or</dd>
<dd>MAF (default is to guess format from file contents).</dd></dl>
<p><b>--refidx</b>, <b>-r</b> &lt;ref_seq&gt; Index of reference sequence for coordinates. Use 0 to indicate the coordinate system of the alignment as a whole. Default is 1, for first sequence.</p>
<p><b>--output-bed</b>, <b>-d</b></p>
<dl> 
 
<dd>(For use with <b>-g</b>) Generate output in bed format rather than GFF.</dd>
</dl>
<p><b>--verbose</b>, <b>-v</b> Verbose mode. Print messages to stderr describing what the program is doing.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl>
