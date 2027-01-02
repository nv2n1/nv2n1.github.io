---
title: "simkaCount(1)"
name: "simkacount"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simkacount/"
description: "simkaCount – comparative metagenomics method dedicated to NGS datasets"
---

<p>simkaCount – comparative metagenomics method dedicated to NGS datasets</p> <h2>DESCRIPTION</h2>
<p>ERROR: Unknown parameter '-h' ERROR: Option '-out-tmp-simka' is mandatory ERROR: Option '-bank-name' is mandatory ERROR: Option '-bank-index' is mandatory ERROR: Option '-min-read-size' is mandatory ERROR: Option '-min-shannon-index' is mandatory ERROR: Option '-max-reads' is mandatory ERROR: Option '-nb-datasets' is mandatory ERROR: Option '-nb-partitions' is mandatory ERROR: Option '-in' is mandatory</p>
<p>[SimkaCount options]</p>
<dl> 
<dt><b>-nb-cores</b></dt> 
<dd>(1 arg) : number of cores [default '0']</dd> 
<dt><b>-verbose</b></dt> 
<dd>(1 arg) : verbosity level [default '1']</dd> 
<dt><b>-version</b></dt> 
<dd>(0 arg) : version</dd> 
<dt><b>-help</b></dt> 
<dd>(0 arg) : help</dd> 
<dt><b>-out-tmp-simka</b></dt> 
<dd>(1 arg) : tmp output</dd> 
<dt><b>-bank-name</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-bank-index</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-min-read-size</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-min-shannon-index</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-max-reads</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-nb-datasets</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-nb-partitions</b></dt> 
<dd>(1 arg) : bank name</dd> 
<dt><b>-in</b></dt> 
<dd>(1 arg) : reads file</dd> 
<dt><b>-kmer-size</b></dt> 
<dd>(1 arg) : size of a kmer [default '31']</dd> 
<dt><b>-abundance-min</b></dt> 
<dd>(1 arg) : min abundance threshold for solid kmers [default '0']</dd> 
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
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Shayan Doust for the Debian distribution and can be used for any other usage of the program.</p>
