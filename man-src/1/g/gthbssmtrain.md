---
title: "gthbssmtrain(1)"
name: "gthbssmtrain"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gthbssmtrain/"
description: "gthbssmtrain – train splice site model"
---

<p>gthbssmtrain – train splice site model</p> <h2>SYNOPSIS</h2>
<pre><code>gthbssmtrain [option ...] GFF3_file</code></pre><h2>DESCRIPTION</h2>
<p>Create BSSM training data from annotation given in GFF3_file.</p> <h2>OPTIONS</h2>
<p><b>-outdir</b></p>
<p>set name of output directory to which the training files are written default: training_data</p>
<p><b>-gcdonor</b></p>
<p>extract training data for GC donor sites default: yes</p>
<p><b>-filtertype</b></p>
<p>set type of features to used for filtering (usually 'exon' or 'CDS') default: exon</p>
<p><b>-goodexoncount</b></p>
<p>set the minimum number of good exons a feature must have to be included into the training data default: 1</p>
<p><b>-cutoff</b></p>
<p>set the minimum score an exon must have to count towards the ``good exon count'' (exons without a score count as good) default: 1.00</p>
<p><b>-extracttype</b></p>
<p>set type of features to be extracted as exons (usually 'exon' or 'CDS') default: CDS</p>
<p><b>-seqfile</b></p>
<p>set the sequence file from which to take the sequences default: undefined</p>
<p><b>-encseq</b></p>
<p>set the encoded sequence indexname from which to take the sequences default: undefined</p>
<p><b>-seqfiles</b></p>
<p>set the sequence files from which to extract the features use '--' to terminate the list of sequence files</p>
<p><b>-matchdesc</b></p>
<p>search the sequence descriptions from the input files for the desired sequence IDs (in GFF3), reporting the first match default: no</p>
<p><b>-matchdescstart</b></p>
<p>exactly match the sequence descriptions from the input files for the desired sequence IDs (in GFF3) from the beginning to the first whitespace default: no</p>
<p><b>-usedesc</b></p>
<p>use sequence descriptions to map the sequence IDs (in GFF3) to actual sequence entries. If a description contains a sequence range (e.g., III:1000001..2000000), the first part is used as sequence ID ('III') and the first range position as offset ('1000001') default: no</p>
<p><b>-regionmapping</b></p>
<p>set file containing sequence-region to sequence file mapping default: undefined</p>
<p><b>-seed</b></p>
<p>set seed for random number generator manually 0 generates a seed from the current time and the process id default: 0</p>
<p><b>-v</b></p>
<p>be verbose default: no</p>
<p><b>-gzip</b></p>
<p>write gzip compressed output files default: no</p>
<p><b>-bzip2</b></p>
<p>write bzip2 compressed output files default: no</p>
<p><b>-force</b></p>
<p>force writing to output files default: no</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
