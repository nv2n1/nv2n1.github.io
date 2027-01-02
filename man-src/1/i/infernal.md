---
title: "infernal(1)"
name: "infernal"
section: "1"
letter: "i"
url: "/docs/linux/man/1-infernal/"
description: "Infernal – sequence analysis using profiles of RNA sequence and secondary structure consensus"
---

<p>Infernal – sequence analysis using profiles of RNA sequence and secondary structure consensus</p>
 <h2>SYNOPSIS</h2>
<p>cmalign Align sequences to a covariance model</p><pre><code>cmbuild
Construct covariance model(s) from structurally annotated RNA multiple sequence alignment(s)</code></pre><p>cmcalibrate Fit exponential tails for covariance model E-value determination</p><p>cmconvert Convert Infernal covariance model files</p><p>cmemit Sample sequences from a covariance model</p><p>cmfetch Retrieve covariance model(s) from a file</p><p>cmpress Prepare a covariance model database for cmscan</p><p>cmscan Search sequence(s) against a covariance model database</p><p>cmsearch Search covariance model(s) against a sequence database</p><p>cmstat summary statistics for a covariance model file</p><h2>DESCRIPTION</h2>
<p>Infernal is a suite of several programs for structural RNA sequence alignment and database homology search. It uses probabilistic models called &quot;covariance models&quot; (CMs) to represent the likely evolutionary homologs of a multiple alignment (or single sequence) of a structural RNA sequence family.</p>
<p>Along with the Rfam database of RNA families and associated CMs (http://rfam.sanger.ac.uk), Infernal can be used to annotate homologs of known structural RNA families in genomes.</p>
<p>Infernal is closely related to the HMMER software suite for sequence family analysis using profile HMMs (http://hmmer.org), but is designed specifically for structural RNA sequence families. In addition to modeling the conserved sequence of a family as profile HMMs do, CMs model the family's conserved, well-nested (non-pseudoknotted) secondary structure as well. Consequently, CM search and alignment methods are relatively computationally expensive. Infernal uses profile HMMs as filters and for deriving constraints to make the CM methods more practical.</p>
<p>Infernal is used in three main modes: to search a sequence database for new homologs of an RNA family (or annotate homologs in a genome); to search a CM database (like Rfam) to find what known family a query sequence belongs to; and to automatically construct large multiple alignments (i.e. with an effectively unlimited number of sequences) using a CM representative of a sequence family.</p>
<p>Suppose you have a structurally annotated multiple sequence alignment of a RNA sequence family of interest, and you want to search a sequence database for additional homologs. The <b>cmbuild</b> program builds covariance model(s) from multiple alignment(s) and <b>cmcalibrate</b> determines important parameters for estimating the statistical significance of database hits to the model in subsequent searches.</p>
<p>The <b>cmsearch</b> program searches CM(s) against a sequence database.</p>
<p>Suppose you have sequence(s) that you want to analyze using a Infernal-based CM database like Rfam (http://rfam.sanger.ac.uk). The <b>cmpress</b> program formats a covariance model (such as the file you would download from Rfam) into a Infernal binary database. The <b>cmscan</b> program searches sequence(s) against that database.</p>
<p>Suppose you want to align lots of sequences. You can construct a manageably small structural alignment of a representative set of sequences, build a CM with <b>cmbuild,</b> and use the <b>cmalign</b> program to align any number of sequences to that CM.</p>
<p>Infernal also includes some auxiliary tools for working with large CM databases. <b>cmfetch</b> fetches one or more CMs from a database. <b>cmstat</b> prints summary statistics about a CM file.</p>
<p>For compatibility with previous versions of Infernal, as well as with HMMER, the <b>cmconvert</b> program converts CM files to a few other formats.</p>
<p>The <b>cmemit</b> program generates (simulates) &quot;homologous&quot; sequences by sampling from a CM. It can also generate a &quot;consensus&quot; sequence.</p>
<p>Each program has its own man page.</p>

 <h2>SEE ALSO</h2>
<p>This is a summary man page for the entire Infernal package. See individual man pages <b>[cmbuild(1),</b> for example] for usage, options, and description of each program in the package.</p>

<p>For complete documentation, see the user guide that came with your Infernal distribution (Userguide.pdf); or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your Infernal source distribution, or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
