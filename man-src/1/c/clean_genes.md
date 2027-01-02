---
title: "clean_genes(1)"
name: "clean_genes"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clean_genes/"
description: "clean_genes – Given a GFF describing a set of genes and a corresponding"
---

<p>clean_genes – Given a GFF describing a set of genes and a corresponding</p> <h2>DESCRIPTION</h2>
<p>Given a GFF describing a set of genes and a corresponding multiple alignment, output a new GFF with only those genes that meet certain &quot;cleanliness&quot; criteria. The coordinates in the GFF are assumed to correspond to the reference sequence in the alignment, which is assumed to be the first one listed. Default behavior is simply to require that all annotated start/stop codons and splice sites are valid in the reference sequence (GT-AG, GC-AG, and AT-AC splice sites are allowed). This can be used with an &quot;alignment&quot; consisting of a single sequence to filter out incorrect annotations. Options are available to impose additional criteria as well, mostly having to do with conservation across species (see the '--conserved' option in particular).</p> <h2>SYNOPSIS</h2>
<pre><code>clean_genes [options] &lt;gff_fname&gt; &lt;msa_fname&gt;</code></pre><h2>OPTIONS</h2>
<p><b>--start</b>, <b>-s</b></p>
<dl> 
 
<dd>Require conserved start codons (all species)</dd>
</dl>
<p><b>--stop</b>, <b>-t</b></p>
<dl> 
 
<dd>Require conserved stop codons (all species)</dd>
</dl>
<p><b>--splice</b>, <b>-l</b></p>
<dl> 
<dt>Require conserved splice sites (all species).</dt> 
<dd>By default,</dd>
<dd>only GT-AG, GC-AG, and AT-AC splice sites are allowed (see also <b>--splice-strict</b>)</dd></dl>
<p><b>--fshift</b>, <b>-f</b></p>
<dl> 
<dt>Require that no frame-shift gap is present in any species.</dt> 
<dd>Frame</dd> 
<dt>shifts are evaluated with respect to the reference sequence.</dt> 
<dd>Gaps</dd>
<dd>that have non-multiple-of-three lengths are allowed if compensatory gaps occur nearby (see source code for details).</dd></dl>
<p><b>--nonsense</b>, <b>-n</b></p>
<dl> 
 
<dd>Require that no premature stop codon is present in any species.</dd>
</dl>
<p><b>--conserved</b>, <b>-c</b></p>
<dl> 
 
<dd>Implies <b>--start</b>, <b>--stop</b>, <b>--splice</b>, <b>--fshift</b>, and <b>--nonsense</b>. Recommended option for cross-species analysis.</dd>
</dl>
<p><b>--N-limit</b>, <b>-N</b> &lt;f&gt;</p>
<dl> 
 
<dd>Maximum fraction of bases aligned to CDSs that are Ns in any species (&lt;f&gt; must be between 0 and 1). Default is 0.05. Set to 1 to allow any number of Ns.</dd>
</dl>
<p><b>--clean-gaps</b>, <b>-e</b></p>
<dl> 
<dt>Require all cds gaps to be multiples of three in length.</dt> 
<dd>Can be</dd>
<dd>used with <b>--conserved</b>.</dd></dl>
<p><b>--indel-strict</b>, <b>-I</b></p>
<dl> 
<dt>Implies <b>--clean_gaps</b>, usually used with <b>--conserved</b>.</dt> 
<dd>Prohibits</dd>
<dd>overlapping cds gaps in different sequences, gaps near cds boundaries, and gaps in the reference sequence within and between flanking features (splice sites, etc.; see code for details). Designed for use in training a phylo-HMM with an indel model.</dd></dl>
<p><b>--splice-strict</b>, <b>-C</b></p>
<dl> 
<dt>Implies <b>--splice</b>.</dt> 
<dd>Allow only GT-AG canonical splice sites. Useful</dd>
<dd>when training a gene finder with a simple model for splice sites.</dd></dl>
<p><b>--groupby</b>, <b>-g</b> &lt;tag&gt;</p>
<dl> 
 
<dd>Group features according to specified tag (default &quot;transcript_id&quot;). If any feature within a group fails, the entire group will be discarded. By choosing to group features according to different criteria, you can make the program &quot;clean&quot; the data set at different levels. For example, to clean at the level of individual exons, add a tag like &quot;exon_id&quot; to indicate exons (see the program &quot;refeature&quot;), and then invoke clean_genes with &quot;--groupby exon_id&quot;.</dd>
</dl>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
<dt>Alignment file format.</dt> 
<dd>Default is to guess format from file</dd>
<dd>contents.</dd></dl>
<p><b>--refseq</b>, <b>-r</b> &lt;seqfile.fa&gt;</p>
<dl> 
<dt>(Required with <b>--msa-format</b> MAF)</dt> 
<dd>Complete reference</dd>
<dd>sequence for alignment (FASTA format).</dd></dl>
<p><b>--offset5</b>, <b>-o</b> &lt;n&gt;</p>
<dl> 
<dt>(Default 0)</dt> 
<dd>Offset of canonical &quot;GT&quot; with respect to boundary</dd> 
<dt>on *intron side* of annotated 5' splice sites.</dt> 
<dd>Useful with</dd>
<dd>annotations that describe a window around the canonical splice site.</dd></dl>
<p><b>--offset3</b>, <b>-p</b> &lt;n&gt;</p>
<dl> 
<dt>(Default 0)</dt> 
<dd>Offset of canonical &quot;AG&quot; with respect to boundary</dd>
<dd>on intron side of annotated 3' splice sites.</dd></dl>
<p><b>--log</b>, <b>-L</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Write human-readable log to specified file.</dd>
</dl>
<p><b>--machine-log</b>, <b>-M</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Like <b>--log</b>, but produces more concise, machine-readable log.</dd>
</dl>
<p><b>--stats</b>, <b>-S</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Write statistics on retained and discarded features to specified file.</dd>
</dl>
<p><b>--discards</b>, <b>-d</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Write discarded features to specified file.</dd>
</dl>
<p><b>--no-output</b>, <b>-x</b></p>
<dl> 
<dt>Suppress output of &quot;cleaned&quot; features to stdout.</dt> 
<dd>Useful if only</dd>
<dd>log file and/or stats are of interest.</dd></dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl>
<p>NOTES: Feature types are defined as follows.</p>
<dl> 
<dt>coding exon</dt> 
<dd>&lt;-&gt; &quot;CDS&quot;</dd> 
<dt>start codon</dt> 
<dd>&lt;-&gt; &quot;start_codon&quot;</dd> 
<dt>stop codon</dt> 
<dd>&lt;-&gt; &quot;stop_codon&quot;</dd>
<dd>5' splice site &lt;-&gt; &quot;5'splice&quot; 3' splice site &lt;-&gt; &quot;3'splice&quot;</dd> 
 
<dd>In addition, splice sites in UTR can be separately designated as &quot;5'splice_utr&quot; and &quot;3'splice_utr&quot;. Errors in these sites will be given a different code in the log files, which can be useful for tracking purposes.</dd> 
 
<dd>If evaluation is done at the level of individual exons (see <b>--groupby</b>), then splice sites are considered independently rather than in the context of introns. As a result, the exons flanking a GT-AC or AT-AG intron might (misleadingly) be considered &quot;clean&quot;.</dd> 
 
<dd>With <b>--fshift</b> and <b>--nonsense</b>, it is possible for entries to pass through that have stop codons in the frame of the *reference* sequence, although they do not have any in their own frame. Use <b>--clean-gaps</b> instead to guarantee that no stop codons occur in any sequence in the frame of the reference sequence.</dd></dl>
