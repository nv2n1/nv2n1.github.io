---
title: "minia(1)"
name: "minia"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minia/"
description: "minia – short-read biological sequence assembler"
---

<p>minia – short-read biological sequence assembler</p> <h2>DESCRIPTION</h2>
<p>Specifiy <b>-in</b></p>
<p>[minia options]</p>
<dl> 
 
<dd>[assembly options]</dd>
</dl>
<dl> 
<dt><b>-in</b></dt> 
<dd>(1 arg) : input reads (fasta/fastq/compressed) or hdf5 file [default '']</dd> 
<dt><b>-keep-isolated</b> (0 arg) :</dt> 
<dd>keep short (&lt;= max(2k, 150 bp)) isolated output sequences</dd> 
<dt><b>-traversal</b></dt> 
<dd>(1 arg) : traversal type ('contig', 'unitig') [default 'contig']</dd> 
<dt><b>-fasta-line</b></dt> 
<dd>(1 arg) : number of nucleotides per line in fasta output (0 means one line) [default '0']</dd>
<dd>[graph simplifications options]</dd></dl>
<dl> 
<dt><b>-no-bulge-removal</b></dt> 
<dd>(0 arg) : ask to not perform bulge removal</dd> 
<dt><b>-no-tip-removal</b></dt> 
<dd>(0 arg) : ask to not perform tip removal</dd> 
<dt><b>-no-ec-removal</b></dt> 
<dd>(0 arg) : ask to not perform erroneous connection removal</dd> 
<dt><b>-tip-len-topo-kmult</b></dt> 
<dd>(1 arg) : remove all tips of length &lt;= k * X bp [default '2.500000']</dd> 
<dt><b>-tip-len-rctc-kmult</b></dt> 
<dd>(1 arg) : remove tips that pass coverage criteria, of length &lt;= k * X bp [default '10.000000']</dd> 
<dt><b>-tip-rctc-cutoff</b></dt> 
<dd>(1 arg) : tip relative coverage coefficient: mean coverage of neighbors &gt; X * tip coverage [default '2.000000']</dd> 
<dt><b>-bulge-len-kmult</b></dt> 
<dd>(1 arg) : bulges shorter than k*X bp are candidate to be removed [default '3.000000']</dd> 
<dt><b>-bulge-len-kadd</b></dt> 
<dd>(1 arg) : bulges shorter than k+X bp are candidate to be removed [default '100']</dd> 
<dt><b>-bulge-altpath-kadd</b></dt> 
<dd>(1 arg) : explore up to k+X nodes to find alternative path [default '50']</dd> 
<dt><b>-bulge-altpath-covmult</b> (1 arg) :</dt> 
<dd>bulges of coverage &lt;= X*cov_altpath will be removed [default '1']</dd> 
<dt><b>-ec-len-kmult</b></dt> 
<dd>(1 arg) : EC shorter than k*X bp are candidates to be removed [default '9.000000']</dd> 
<dt><b>-ec-rctc-cutoff</b></dt> 
<dd>(1 arg) : EC relative coverage coefficient (similar in spirit as tip) [default '4.000000']</dd> 
<dt><b>-no-mphf</b></dt> 
<dd>(0 arg) : don't construct the MPHF</dd>
<dd>[kmer count options]</dd></dl>
<dl> 
<dt><b>-kmer-size</b></dt> 
<dd>(1 arg) : size of a kmer [default '31']</dd> 
<dt><b>-abundance-min</b></dt> 
<dd>(1 arg) : min abundance threshold for solid kmers [default '2']</dd> 
<dt><b>-abundance-max</b></dt> 
<dd>(1 arg) : max abundance threshold for solid kmers [default '2147483647']</dd> 
<dt><b>-abundance-min-threshold</b></dt> 
<dd>(1 arg) : min abundance hard threshold (only used when min abundance is &quot;auto&quot;) [default '2']</dd> 
<dt><b>-histo-max</b></dt> 
<dd>(1 arg) : max number of values in kmers histogram [default '10000']</dd> 
<dt><b>-solidity-kind</b></dt> 
<dd>(1 arg) : way to compute counts of several files (sum, min, max, one, all, custom) [default 'sum']</dd> 
<dt><b>-solidity-custom</b></dt> 
<dd>(1 arg) : when solidity-kind is custom, specifies list of files where kmer must be present [default '']</dd> 
<dt><b>-max-memory</b></dt> 
<dd>(1 arg) : max memory (in MBytes) [default '5000']</dd> 
<dt><b>-max-disk</b></dt> 
<dd>(1 arg) : max disk (in MBytes) [default '0']</dd> 
<dt><b>-solid-kmers-out</b></dt> 
<dd>(1 arg) : output file for solid kmers (only when constructing a graph) [default '']</dd> 
<dt><b>-out</b></dt> 
<dd>(1 arg) : output file [default '']</dd> 
<dt><b>-out-dir</b></dt> 
<dd>(1 arg) : output directory [default '.']</dd> 
<dt><b>-out-tmp</b></dt> 
<dd>(1 arg) : output directory for temporary files [default '.']</dd> 
<dt><b>-out-compress</b></dt> 
<dd>(1 arg) : h5 compression level (0:none, 9:best) [default '0']</dd> 
<dt><b>-storage-type</b></dt> 
<dd>(1 arg) : storage type of kmer counts ('hdf5' or 'file') [default 'hdf5']</dd> 
<dt><b>-histo2D</b></dt> 
<dd>(1 arg) : compute the 2D histogram (with first file = genome, remaining files = reads) [default '0']</dd> 
<dt><b>-histo</b></dt> 
<dd>(1 arg) : output the kmer abundance histogram [default '0']</dd>
<dd>[kmer count, advanced performance tweaks options]</dd></dl>
<dl> 
<dt><b>-minimizer-type</b></dt> 
<dd>(1 arg) : minimizer type (0=lexi, 1=freq) [default '0']</dd> 
<dt><b>-minimizer-size</b></dt> 
<dd>(1 arg) : size of a minimizer [default '10']</dd> 
<dt><b>-repartition-type</b> (1 arg) :</dt> 
<dd>minimizer repartition (0=unordered, 1=ordered) [default '0']</dd>
<dd>[bloom options]</dd></dl>
<dl> 
<dt><b>-bloom</b></dt> 
<dd>(1 arg) : bloom type ('basic', 'cache', 'neighbor') [default 'neighbor']</dd> 
<dt><b>-debloom</b></dt> 
<dd>(1 arg) : debloom type ('none', 'original' or 'cascading') [default 'cascading']</dd> 
<dt><b>-debloom-impl</b> (1 arg) :</dt> 
<dd>debloom impl ('basic', 'minimizer') [default 'minimizer']</dd>
<dd>[branching options]</dd></dl>
<dl> 
<dt><b>-branching-nodes</b> (1 arg) :</dt> 
<dd>branching type ('none' or 'stored') [default 'stored']</dd> 
<dt><b>-topology-stats</b></dt> 
<dd>(1 arg) : topological information level (0 for none) [default '0']</dd>
<dd>[general options]</dd></dl>
<dl> 
<dt><b>-config-only</b></dt> 
<dd>(0 arg) : dump config only</dd> 
<dt><b>-nb-cores</b></dt> 
<dd>(1 arg) : number of cores [default '0']</dd> 
<dt><b>-verbose</b></dt> 
<dd>(1 arg) : verbosity level [default '1']</dd> 
<dt><b>-integer-precision</b> (1 arg) :</dt> 
<dd>integers precision (0 for optimized value) [default '0']</dd> 
<dt>[debug</dt> 
<dd>options]</dd> 
<dt><b>-redo-bcalm</b></dt> 
<dd>(0 arg) : debug function, redo the bcalm algo</dd> 
<dt><b>-skip-bcalm</b></dt> 
<dd>(0 arg) : same, but skip bcalm</dd> 
<dt><b>-redo-bglue</b></dt> 
<dd>(0 arg) : same, but redo bglue</dd> 
<dt><b>-skip-bglue</b></dt> 
<dd>(0 arg) : same, but skip bglue</dd> 
<dt><b>-redo-links</b></dt> 
<dd>(0 arg) : same, but redo links</dd> 
<dt><b>-skip-links</b></dt> 
<dd>(0 arg) : same, but skip links</dd> 
<dt><b>-nb-glue-partitions</b> (1 arg) :</dt> 
<dd>number of glue partitions (automatically calculated by default) [default '0']</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
