---
title: "velvetg_127_long(1)"
name: "velvetg_127_long"
section: "1"
letter: "v"
url: "/docs/linux/man/1-velvetg_127_long/"
description: "velvetg_127_long – de Bruijn graph construction, error removal and repeat resolution (MAXKMERLENGTH = 127, LONGSEQUENCES)"
---

<p>velvetg_127_long – de Bruijn graph construction, error removal and repeat resolution (MAXKMERLENGTH = 127, LONGSEQUENCES)</p> <h2>DESCRIPTION</h2>
<p>Usage: ./velvetg directory [options]</p>
<dl> 
<dt>directory</dt> 
<dd>: working directory name</dd>
</dl> <h3>Standard options:</h3>
<dl> 
<dt><b>-cov_cutoff</b> &lt;floating-point|auto&gt;</dt> 
<dd>: removal of low coverage nodes AFTER tour bus or allow the system to infer it</dd>
<dd>(default: no removal)</dd></dl>
<dl> 
<dt><b>-ins_length</b> &lt;integer&gt;</dt> 
<dd>: expected distance between two paired end reads (default: no read pairing)</dd> 
<dt><b>-read_trkg</b> &lt;yes|no&gt;</dt> 
<dd>: tracking of short read positions in assembly (default: no tracking)</dd> 
<dt><b>-min_contig_lgth</b> &lt;integer&gt;</dt> 
<dd>: minimum contig length exported to contigs.fa file (default: hash length * 2)</dd> 
<dt><b>-amos_file</b> &lt;yes|no&gt;</dt> 
<dd>: export assembly to AMOS file (default: no export)</dd> 
<dt><b>-exp_cov</b> &lt;floating point|auto&gt;</dt> 
<dd>: expected coverage of unique regions or allow the system to infer it</dd>
<dd>(default: no long or paired-end read resolution)</dd></dl>
<p><b>-long_cov_cutoff</b> &lt;floating-point&gt;: removal of nodes with low long-read coverage AFTER tour bus</p>
<dl> 
 
<dd>(default: no removal)</dd>
</dl> <h3>Advanced options:</h3>
<dl> 
<dt><b>-ins_length</b>* &lt;integer&gt;</dt> 
<dd>: expected distance between two paired-end reads in the respective short-read dataset (default: no read pairing)</dd> 
<dt><b>-ins_length_long</b> &lt;integer&gt;</dt> 
<dd>: expected distance between two long paired-end reads (default: no read pairing)</dd> 
<dt><b>-ins_length</b>*_sd &lt;integer&gt;</dt> 
<dd>: est. standard deviation of respective dataset (default: 10% of corresponding length)</dd>
<dd>[replace '*' by nothing, '2' or '_long' as necessary]</dd></dl>
<dl> 
<dt><b>-scaffolding</b> &lt;yes|no&gt;</dt> 
<dd>: scaffolding of contigs used paired end information (default: on)</dd> 
<dt><b>-max_branch_length</b> &lt;integer&gt;</dt> 
<dd>: maximum length in base pair of bubble (default: 100)</dd>
</dl>
<p><b>-max_divergence</b> &lt;floating-point&gt;: maximum divergence rate between two branches in a bubble (default: 0.2)</p>
<dl> 
<dt><b>-max_gap_count</b> &lt;integer&gt;</dt> 
<dd>: maximum number of gaps allowed in the alignment of the two branches of a bubble (default: 3)</dd> 
<dt><b>-min_pair_count</b> &lt;integer&gt;</dt> 
<dd>: minimum number of paired end connections to justify the scaffolding of two long contigs (default: 5)</dd> 
<dt><b>-max_coverage</b> &lt;floating point&gt;</dt> 
<dd>: removal of high coverage nodes AFTER tour bus (default: no removal)</dd> 
<dt><b>-coverage_mask</b> &lt;int&gt;</dt> 
<dd>: minimum coverage required for confident regions of contigs (default: 1)</dd> 
<dt><b>-long_mult_cutoff</b> &lt;int&gt;</dt> 
<dd>: minimum number of long reads required to merge contigs (default: 2)</dd> 
<dt><b>-unused_reads</b> &lt;yes|no&gt;</dt> 
<dd>: export unused reads in UnusedReads.fa file (default: no)</dd> 
<dt><b>-alignments</b> &lt;yes|no&gt;</dt> 
<dd>: export a summary of contig alignment to the reference sequences (default: no)</dd> 
<dt><b>-exportFiltered</b> &lt;yes|no&gt;</dt> 
<dd>: export the long nodes which were eliminated by the coverage filters (default: no)</dd> 
<dt><b>-clean</b> &lt;yes|no&gt;</dt> 
<dd>: remove all the intermediary files which are useless for recalculation (default : no)</dd> 
<dt><b>-very_clean</b> &lt;yes|no&gt;</dt> 
<dd>: remove all the intermediary files (no recalculation possible) (default: no)</dd> 
<dt><b>-paired_exp_fraction</b> &lt;double&gt;</dt> 
<dd>: remove all the paired end connections which less than the specified fraction of the expected count (default: 0.1)</dd> 
<dt><b>-shortMatePaired</b>* &lt;yes|no&gt;</dt> 
<dd>: for mate-pair libraries, indicate that the library might be contaminated with paired-end reads (default no)</dd> 
<dt><b>-conserveLong</b> &lt;yes|no&gt;</dt> 
<dd>: preserve sequences with long reads in them (default no)</dd>
</dl> <h3>Output:</h3>
<dl> 
<dt>directory/contigs.fa</dt> 
<dd>: fasta file of contigs longer than twice hash length</dd> 
<dt>directory/stats.txt</dt> 
<dd>: stats file (tab-spaced) useful for determining appropriate coverage cutoff</dd> 
<dt>directory/LastGraph</dt> 
<dd>: special formatted file with all the information on the final graph</dd> 
<dt>directory/velvet_asm.afg</dt> 
<dd>: (if requested) AMOS compatible assembly file</dd>
</dl>
