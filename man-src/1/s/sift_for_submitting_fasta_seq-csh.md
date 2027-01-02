---
title: "SIFT_for_submitting_fasta_seq.csh(1)"
name: "sift_for_submitting_fasta_seq-csh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sift_for_submitting_fasta_seq-csh/"
description: "SIFT_for_submitting_fasta_seq.csh – predict effect of an amino acid substitution on protein function"
---

<p>SIFT_for_submitting_fasta_seq.csh – predict effect of an amino acid substitution on protein function</p> <h2>SYNOPSIS</h2>
<pre><code>SIFT_for_submitting_fasta_seq.csh &lt;FASTA_FILE&gt; &lt;BLAST_DB&gt; &lt;SUBSTITUTIONS_FILE&gt; [BLAST_PROCESSORS]</code></pre><h2>DESCRIPTION</h2>
<p>SIFT predicts whether an amino acid substitution affects protein function based on sequence homology and the physical properties of amino acids.</p>
<p>Results are stored in <i>./&lt;seq_file&gt;.SIFTprediction</i>.</p>
<p>This program is used for FASTA input and is part of the SIFT suite.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;FASTA_FILE&gt;</dt> 
<dd>Protein sequence in fasta format.</dd> 
<dt>&lt;BLAST_DB&gt;</dt> 
<dd>Protein database to search. These sequences are assumed to be functional.</dd> 
<dt>&lt;SUBSTITUTIONS_FILE&gt;</dt> 
<dd>File of substitutions to be predicted. See /usr/share/doc/sift/examples/lacI.subst for an example of the format. If you give '-', scores for all mutations of the entire protein sequence are printed.</dd> 
<dt>[BLAST_PROCESSORS]</dt> 
<dd>Number of processors/cores to use when running blast via the <b>-a</b> argument.</dd>
</dl> <h2>EXAMPLES</h2>
<pre> SIFT_for_submitting_fasta_seq.csh /usr/share/doc/sift/examples/lacI.fasta [BLAST_DB] /usr/share/doc/sift/examples/lacI.subst
</pre> <h2>AUTHOR</h2>
<p>Pauline Ng</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>(C) Copyright 1993-2001, Fred Hutchinson Cancer Research Center</p>
<p>Noncommercial license. See /usr/share/doc/sift/copyright for details.</p> <h2>SEE ALSO</h2>
<p>info_on_seqs</p>
