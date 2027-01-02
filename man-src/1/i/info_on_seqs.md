---
title: "info_on_seqs(1)"
name: "info_on_seqs"
section: "1"
letter: "i"
url: "/docs/linux/man/1-info_on_seqs/"
description: "info_on_seqs – perform final step of SIFT prediction"
---

<p>info_on_seqs – perform final step of SIFT prediction</p> <h2>SYNOPSIS</h2>
<pre><code>info_on_seqs &lt;FASTA_FILE&gt; &lt;SUBSTITUTIONS_FILE&gt; &lt;OUTPUT&gt;</code></pre><h2>DESCRIPTION</h2>
<p>You should use SIFT_for_submitting_fasta_seq.csh instead of this program unless you know what you are doing.</p>
<p>This program prepares the final SIFT prediction. In addition to the command line arguments, it expects certain files present <i>next to</i> the FASTA_FILE.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;FASTA_FILE&gt;</dt> 
<dd>Protein sequence in fasta format.</dd> 
<dt>&lt;SUBSTITUTIONS_FILE&gt;</dt> 
<dd>File of substitutions to be predicted. See /usr/share/doc/sift/examples/lacI.subst for an example of the format. If you give '-', scores for all mutations of the entire protein sequence are printed.</dd> 
<dt>&lt;OUTPUT&gt;</dt> 
<dd>Output file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Pauline Ng</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>(C) Copyright 1993-2001, Fred Hutchinson Cancer Research Center</p>
<p>Noncommercial license. See /usr/share/doc/sift/copyright for details.</p> <h2>SEE ALSO</h2>
<p>SIFT_for_submitting_fasta_seq.csh</p>
