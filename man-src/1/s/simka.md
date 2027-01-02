---
title: "simka(1)"
name: "simka"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simka/"
description: "simka – comparative metagenomics method dedicated to NGS datasets"
---

<p>simka – comparative metagenomics method dedicated to NGS datasets</p> <h2>DESCRIPTION</h2>
<p>ERROR: Unknown parameter '-h' ERROR: Option '-in' is mandatory ERROR: Option '-out-tmp' is mandatory ERROR: Option '-in' is mandatory</p>
<p>[Simka options]</p>
<dl> 
<dt><b>-in</b></dt> 
<dd>(1 arg) : input file of samples. One sample per line: id1: filename1...</dd> 
<dt><b>-out</b></dt> 
<dd>(1 arg) : output directory for result files (distance matrices) [default './simka_results']</dd> 
<dt><b>-out-tmp</b></dt> 
<dd>(1 arg) : output directory for temporary files</dd> 
<dt><b>-keep-tmp</b></dt> 
<dd>(0 arg) : keep temporary files</dd> 
<dt><b>-data-info</b> (0 arg) :</dt> 
<dd>compute (and display) information before running Simka, such as the number of reads per dataset</dd> 
<dt><b>-verbose</b></dt> 
<dd>(1 arg) : verbosity level [default '1']</dd> 
<dt><b>-version</b></dt> 
<dd>(0 arg) : version</dd> 
<dt><b>-help</b></dt> 
<dd>(0 arg) : help</dd>
<dd>[distance options]</dd></dl>
<dl> 
<dt><b>-simple-dist</b></dt> 
<dd>(0 arg) : compute all simple distances (Chord, Hellinger...)</dd> 
<dt><b>-complex-dist</b> (0 arg) :</dt> 
<dd>compute all complex distances (Jensen-Shannon...)</dd>
<dd>[kmer options]</dd></dl>
<dl> 
<dt><b>-kmer-size</b></dt> 
<dd>(1 arg) : size of a kmer [default '21']</dd> 
<dt><b>-abundance-min</b></dt> 
<dd>(1 arg) : min abundance a kmer need to be considered [default '2']</dd> 
<dt><b>-abundance-max</b></dt> 
<dd>(1 arg) : max abundance a kmer can have to be considered [default '999999999']</dd> 
<dt><b>-kmer-shannon-index</b> (1 arg) :</dt> 
<dd>minimal Shannon index a kmer should have to be kept. Float in [0,2] [default '0']</dd>
<dd>[read options]</dd></dl>
<dl> 
<dt><b>-max-reads</b></dt> 
<dd>(1 arg) : maximum number of reads per sample to process. Can be <b>-1</b>: use all reads. Can be 0: estimate it [default '-1']</dd> 
<dt><b>-min-read-size</b></dt> 
<dd>(1 arg) : minimal size a read should have to be kept [default '0']</dd> 
<dt><b>-min-shannon-index</b> (1 arg) :</dt> 
<dd>minimal Shannon index a read should have to be kept. Float in [0,2] [default '0']</dd>
<dd>[core options]</dd></dl>
<dl> 
<dt><b>-nb-cores</b></dt> 
<dd>(1 arg) : number of cores [default '0']</dd> 
<dt><b>-max-memory</b> (1 arg) :</dt> 
<dd>max memory (MB) [default '5000']</dd> 
<dt><b>-max-count</b></dt> 
<dd>(1 arg) : maximum number of simultaneous counting jobs (a higher value improve execution time but increase temporary disk usage) [default '']</dd> 
<dt><b>-max-merge</b></dt> 
<dd>(1 arg) : maximum number of simultaneous merging jobs (1 job = 1 core) [default '']</dd>
<dd>[cluster options]</dd></dl>
<dl> 
<dt><b>-count-cmd</b></dt> 
<dd>(1 arg) : command to submit counting job [default '']</dd> 
<dt><b>-merge-cmd</b></dt> 
<dd>(1 arg) : command to submit merging job [default '']</dd> 
<dt><b>-count-file</b> (1 arg) :</dt> 
<dd>filename to the couting job template [default '']</dd> 
<dt><b>-merge-file</b> (1 arg) :</dt> 
<dd>filename to the merging job template [default '']</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Shayan Doust for the Debian distribution and can be used for any other usage of the program.</p>
