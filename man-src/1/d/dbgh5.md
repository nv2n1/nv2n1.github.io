---
title: "dbgh5(1)"
name: "dbgh5"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbgh5/"
description: "dbgh5 – builds a DeBruijn graph from a set of reads and save it as a HDF5 file"
---

<p>dbgh5 – builds a DeBruijn graph from a set of reads and save it as a HDF5 file</p> <h2>DESCRIPTION</h2>
<p>gatb-core-library</p>
<dl> 
<dt>version</dt> 
<dd>: 1.4.1</dd> 
<dt>build_kmer_size</dt> 
<dd>: 32 64 96 128</dd>
</dl>
<p>[graph options]</p>
<dl> 
<dt><b>-no-mphf</b></dt> 
<dd>(0 arg) : don't construct the MPHF</dd>
<dd>[kmer count options]</dd></dl>
<dl> 
<dt><b>-in</b></dt> 
<dd>(1 arg) : reads file</dd> 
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
<dd>(1 arg) : when solidity-kind is cutom, specifies list of files where kmer must be present [default '']</dd> 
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
<dd>[kmer count, algorithmic options options]</dd></dl>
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
<dt><b>-email</b></dt> 
<dd>(1 arg) : send statistics to the given email address [default '']</dd> 
<dt><b>-email-fmt</b></dt> 
<dd>(1 arg) : 'raw' or 'xml' [default 'raw']</dd> 
<dt><b>-check</b></dt> 
<dd>(1 arg) : check result with previous result [default '']</dd> 
<dt><b>-check-dump</b></dt> 
<dd>(1 arg) : dump some properties of the created graph into a file [default '']</dd> 
<dt>[debug</dt> 
<dd>options]</dd> 
<dt><b>-redo-bcalm</b> (0 arg) :</dt> 
<dd>debug function, redo the bcalm algo</dd> 
<dt><b>-skip-bcalm</b> (0 arg) :</dt> 
<dd>same, but skip bcalm</dd> 
<dt><b>-redo-bglue</b> (0 arg) :</dt> 
<dd>same, but redo bglue</dd> 
<dt><b>-skip-bglue</b> (0 arg) :</dt> 
<dd>same, but skip bglue</dd> 
<dt><b>-redo-links</b> (0 arg) :</dt> 
<dd>same, but redo links</dd> 
<dt><b>-skip-links</b> (0 arg) :</dt> 
<dd>same, but skip links</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
