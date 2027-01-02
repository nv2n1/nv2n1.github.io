---
title: "tRNAscan-SE(1)"
name: "trnascan-se"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trnascan-se/"
description: "tRNAscan-SE – detection of transfer RNA genes in genomic sequence"
---

<p>tRNAscan-SE – detection of transfer RNA genes in genomic sequence</p> <h2>SYNOPSIS</h2>
<pre><code>tRNAscan-SE [-options] &lt;FASTA file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>tRNAscan-SE 2.0.9 (July 2021) Copyright © 2020 Patricia Chan and Todd Lowe</p>
<dl> 
 
<dd>University of California Santa Cruz</dd>
</dl>
<p>Freely distributed under the GNU General Public License (GPLv3)</p>
<dl> 
 
<dd>Scan a sequence file for tRNAs</dd>
</dl>
<p><b>--</b> default: use Infernal &amp; tRNA covariance models</p>
<dl> 
 
<dd>with eukaryotic sequences (use 'Search Mode Options' below to scan other types of sequences)</dd>
</dl>
<p>Search Mode Options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>: search for eukaryotic tRNAs (default)</dd> 
<dt><b>-B</b></dt> 
<dd>: search for bacterial tRNAs</dd> 
<dt><b>-A</b></dt> 
<dd>: search for archaeal tRNAs</dd> 
<dt><b>-M</b> &lt;model&gt;</dt> 
<dd>: search for mitochondrial tRNAs options: mammal, vert</dd> 
<dt><b>-O</b></dt> 
<dd>: search for other organellar tRNAs</dd> 
<dt><b>-G</b></dt> 
<dd>: use general tRNA model (cytoslic tRNAs from all 3 domains included)</dd> 
<dt><b>--mt</b> &lt;model&gt;</dt> 
<dd>: use mito tRNA models for cytosolic/mito detemination (if not specified, only cytosolic isotype-specific model scan will be performed)</dd> 
<dt><b>-I</b></dt> 
<dd>: search using Infernal default use with <b>-E</b>, <b>-B</b>, <b>-A</b>, or <b>-G</b>; optional for <b>-O</b></dd> 
<dt><b>--max</b></dt> 
<dd>: maximum sensitivity mode - search using Infernal without hmm filter (very slow)</dd> 
<dt><b>-L</b></dt> 
<dd>: search using the legacy method (tRNAscan, EufindtRNA, and COVE) use with <b>-E</b>, <b>-B</b>, <b>-A</b> or <b>-G</b></dd> 
<dt><b>-C</b> <b>--cove</b></dt> 
<dd>: search using COVE analysis only (legacy, extremely slow) default use with <b>-O</b></dd> 
<dt><b>-H</b> <b>--breakdown</b></dt> 
<dd>: show breakdown of primary and secondary structure components to covariance model bit scores</dd> 
<dt><b>-D</b> <b>--nopseudo</b></dt> 
<dd>: disable pseudogene checking</dd>
</dl>
<p>Output options:</p>
<dl> 
<dt><b>-o</b> <b>--output</b> &lt;file&gt;</dt> 
<dd>: save final results in &lt;file&gt;</dd> 
<dt><b>-f</b> <b>--struct</b> &lt;file&gt;</dt> 
<dd>: save tRNA secondary structures to &lt;file&gt;</dd> 
<dt><b>-s</b> <b>--isospecific</b> &lt;file&gt;</dt> 
<dd>: save results using isotype-specific models in &lt;file&gt;</dd> 
<dt><b>-m</b> <b>--stats</b> &lt;file&gt;</dt> 
<dd>: save statistics summary for run in &lt;file&gt; (speed, # tRNAs found in each part of search, etc)</dd> 
<dt><b>-b</b> <b>--bed</b> &lt;file&gt;</dt> 
<dd>: save results in BED file format of &lt;file&gt;</dd> 
<dt><b>-j</b> <b>--gff</b> &lt;file&gt;</dt> 
<dd>: save results in GFF3 file format of &lt;file&gt;</dd> 
<dt><b>-a</b> <b>--fasta</b> &lt;file&gt;</dt> 
<dd>: save predicted tRNA sequences in FASTA file format of &lt;file&gt;</dd> 
<dt><b>-l</b> <b>--log</b> &lt;file&gt;</dt> 
<dd>: save log of program progress in &lt;file&gt;</dd> 
<dt><b>--detail</b></dt> 
<dd>: display prediction outputs in detailed view</dd> 
<dt><b>--brief</b></dt> 
<dd>: brief output format (no column headers)</dd> 
<dt>-? #</dt> 
<dd>: '#' in place of &lt;file&gt; chooses default name for output files</dd> 
<dt><b>-p</b> <b>--prefix</b> &lt;label&gt;</dt> 
<dd>: use &lt;label&gt; prefix for all default output file names</dd> 
<dt><b>-d</b> <b>--progress</b></dt> 
<dd>: display program progress messages</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>: quiet mode (credits &amp; run option selections suppressed)</dd> 
<dt><b>-y</b> <b>--hitsrc</b></dt> 
<dd>: show origin of hits (Ts=tRNAscan 1.4, Eu=EufindtRNA, Bo=Both Ts and Eu, Inf=Infernal)</dd>
</dl>
<p>Specify Alternate Cutoffs / Data Files:</p>
<dl> 
<dt><b>-X</b> <b>--score</b> &lt;score&gt;</dt> 
<dd>: set cutoff score (in bits) for reporting tRNAs (default=20)</dd> 
<dt><b>-g</b> <b>--gencode</b> &lt;file&gt;</dt> 
<dd>: use alternate genetic codes specified in &lt;file&gt; for determining tRNA type</dd> 
<dt><b>-z</b> <b>--pad</b> &lt;number&gt;</dt> 
<dd>: use &lt;number&gt; nucleotides padding when passing first-pass tRNA bounds predictions to CM analysis (default=8)</dd> 
<dt><b>--len</b> &lt;length&gt;</dt> 
<dd>: set max length of tRNA intron+variable region for legacy search mode (default=116bp)</dd>
</dl>
<p>Misc Options:</p>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>: print this help message</dd> 
<dt><b>-c</b> <b>--conf</b> &lt;file&gt;</dt> 
<dd>: tRNAscan-SE configuration file (default: tRNAscan-SE.conf)</dd> 
<dt><b>-Q</b> <b>--forceow</b></dt> 
<dd>: do not prompt user before overwriting pre-existing result files (for batch processing)</dd> 
<dt><b>--match</b> &lt;EXPR&gt;</dt> 
<dd>: search only sequences with names matching &lt;EXPR&gt; string (&lt;EXPR&gt; may contain * or ? wildcard chars)</dd> 
<dt><b>--search</b> &lt;EXPR&gt;</dt> 
<dd>: start search at sequence with name matching &lt;EXPR&gt; string and continue to end of input sequence file(s)</dd>
</dl>
<p>Special Advanced Options (for testing &amp; special purposes)</p>
<dl> 
<dt><b>-U</b></dt> 
<dd>: search for tRNAs with alternate models defined in configuration file</dd> 
<dt><b>-t</b> <b>--tscan</b></dt> 
<dd>: search using tRNAscan only (defaults to strict params)</dd> 
<dt><b>--tmode</b> &lt;mode&gt;</dt> 
<dd>: explicitly set tRNAscan params, where &lt;mode&gt;=R or S (R=relaxed, S=strict tRNAscan v1.3 params)</dd> 
<dt><b>-v</b> <b>--verbose</b> &lt;file&gt;</dt> 
<dd>: save verbose tRNAscan 1.3 output to &lt;file&gt;</dd> 
<dt><b>--nomerge</b></dt> 
<dd>: Keep redundant tRNAscan 1.3 hits (don't filter out multiple predictions per tRNA identification)</dd> 
<dt><b>-e</b> <b>--eufind</b></dt> 
<dd>: search using Eukaryotic tRNA finder (EufindtRNA) only (defaults to Normal seach parameters when run alone, or to Relaxed search params when run with Cove)</dd> 
<dt><b>--emode</b> &lt;mode&gt;</dt> 
<dd>: explicitly set EufindtRNA params, where &lt;mode&gt;=R, N, or S (relaxed, normal, or strict)</dd> 
<dt><b>--iscore</b> &lt;score&gt;</dt> 
<dd>: manually set &quot;intermediate&quot; cutoff score for EufindtRNA</dd> 
<dt><b>-r</b> <b>--fsres</b> &lt;file&gt;</dt> 
<dd>: save first-pass scan results from EufindtRNA, tRNAscan, or Infernal hmm in &lt;file&gt; in tabular results format</dd> 
<dt><b>--mid</b></dt> 
<dd>: fast scan mode - search using Infernal with mid-level strictness of hmm filter</dd> 
<dt><b>-F</b> <b>--falsepos</b> &lt;file&gt;</dt> 
<dd>: save first-pass candidate tRNAs in &lt;file&gt; that were then found to be false positives by second-pass analysis</dd> 
<dt><b>--missed</b> &lt;file&gt;</dt> 
<dd>: save all seqs that do NOT have at least one tRNA prediction in them (aka &quot;missed&quot; seqs)</dd> 
<dt><b>--thread</b> &lt;number&gt;</dt> 
<dd>: number of threads used for running infernal (default is to use available threads)</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
