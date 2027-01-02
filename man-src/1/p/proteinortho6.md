---
title: "proteinortho6(1)"
name: "proteinortho6"
section: "1"
letter: "p"
url: "/docs/linux/man/1-proteinortho6/"
description: "proteinortho6 – orthology detection tool"
---

<p>proteinortho6 – orthology detection tool</p> <h2>SYNOPSIS</h2>
<pre><code>proteinortho6 [OPTIONS] FASTA1 FASTA2 [FASTA...]</code></pre><h2>DESCRIPTION</h2>
<p>Proteinortho is a stand-alone tool that is geared towards large datasets and makes use of distributed computing techniques when run on multi-core hardware. It implements an extended version of the reciprocal best alignment heuristic. Proteinortho was applied to compute orthologous proteins in the complete set of all 717 eubacterial genomes available at NCBI at the beginning of 2009. Authors succeeded identifying thirty proteins present in 99% of all bacterial proteomes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e=</b></dt> 
<dd>E-value for blast [default: 1e-05]</dd> 
<dt><b>-p=</b></dt> 
<dd>blast program {blastp+|blastn+|tblastx+|diamond|usearch|ublast|lastp|lastn|rapsearch|topaz|blatp|blatn|mmseqsp|mmseqsn} [default: diamond]</dd> 
<dt><b>-project=</b></dt> 
<dd>prefix for all result file names [default: myproject]</dd> 
<dt><b>-synteny</b></dt> 
<dd>activate PoFF extension to separate similar sequences by contextual adjacencies (requires .gff for each .fasta)</dd> 
<dt><b>-dups=</b></dt> 
<dd>PoFF: number of reiterations for adjacencies heuristic, to determine duplicated regions (default: 0)</dd> 
<dt><b>-cs=</b></dt> 
<dd>PoFF: Size of a maximum common substring (MCS) for adjacency matches (default: 3)</dd> 
<dt><b>-alpha=</b></dt> 
<dd>PoFF: weight of adjacencies vs. sequence similarity (default: 0.5)</dd> 
<dt><b>-desc</b></dt> 
<dd>write description files (for NCBI FASTA input only)</dd> 
<dt><b>-keep</b></dt> 
<dd>stores temporary blast results for reuse</dd> 
<dt><b>-force</b></dt> 
<dd>forces recalculation of blast results in any case</dd> 
<dt><b>-cpus=</b></dt> 
<dd>number of processors to use [default: auto]</dd> 
<dt><b>-selfblast</b></dt> 
<dd>apply selfblast, detects paralogs without orthologs</dd> 
<dt><b>-singles</b></dt> 
<dd>report singleton genes without any hit</dd> 
<dt><b>-identity=</b></dt> 
<dd>min. percent identity of best blast hits [default: 25]</dd> 
<dt><b>-cov=</b></dt> 
<dd>min. coverage of best blast alignments in % [default: 50]</dd> 
<dt><b>-conn=</b></dt> 
<dd>min. algebraic connectivity [default: 0.1]</dd> 
<dt><b>-sim=</b></dt> 
<dd>min. similarity for additional hits (0..1) [default: 0.95]</dd> 
<dt><b>-step=</b></dt> 
<dd>1 -&gt; generate indices 2 -&gt; run blast (and ff-adj, if <b>-synteny</b> is set) 3 -&gt; clustering 0 -&gt; all (default)</dd> 
<dt><b>-binpath=</b></dt> 
<dd>path to your local blast/diamond/... (if not installed globally)</dd> 
<dt><b>-verbose</b></dt> 
<dd>keeps you informed about the progress</dd> 
<dt><b>-clean</b></dt> 
<dd>remove all unnecessary files after processing</dd> 
<dt><b>-debug</b></dt> 
<dd>gives detailed information for bug tracking</dd>
</dl>
<p>More specific blast parameters can be defined by</p>
<dl> 
<dt><b>-subparaBLAST=</b>'[parameters]' (e.g. <b>-subparaBLAST=</b>'-seg no')</dt> 

</dl>
<p>In case jobs should be distributed onto several machines, use</p>
<dl> 
<dt><b>-jobs=M/N</b> If you want to involve multiple machines or separate a Proteinortho run into smaller chunks, use the -jobs=M/N option. First, run 'proteinortho6.pl -steps=1 ...' to generate the indices. Then you can run 'proteinortho6.pl -steps=2 -jobs=M/N ...' to run small chunks separately. Instead of M and N numbers must be set representing the number of jobs you want to divide the run into (M) and the job division to be performed by the process.</dt> 

</dl>
