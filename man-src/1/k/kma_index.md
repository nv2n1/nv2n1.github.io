---
title: "kma_index(1)"
name: "kma_index"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kma_index/"
description: "kma_index – creates the databases needed to run KMA, from a list of fasta files given"
---

<p>kma_index – creates the databases needed to run KMA, from a list of fasta files given</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>kma_index creates the databases needed to run KMA, from a list of fasta files given. Options are: Desc: Default:</dd>
</dl>
<dl> 
<dt><b>-i</b></dt> 
<dd>Input/query file name (STDIN: &quot;--&quot;) None</dd> 
<dt><b>-o</b></dt> 
<dd>Output file Input/template file</dd> 
<dt><b>-batch</b></dt> 
<dd>Batch input file</dd> 
<dt><b>-deCon</b></dt> 
<dd>File with contamination (STDIN: &quot;--&quot;) None/False</dd> 
<dt><b>-batchD</b></dt> 
<dd>Batch decon file</dd> 
<dt><b>-t_db</b></dt> 
<dd>Add to existing DB None/False</dd> 
<dt><b>-k</b></dt> 
<dd>Kmersize 16</dd> 
<dt><b>-k_t</b></dt> 
<dd>Kmersize for template identification 16</dd> 
<dt><b>-k_i</b></dt> 
<dd>Kmersize for indexing 16</dd> 
<dt><b>-ML</b></dt> 
<dd>Minimum length of templates kmersize (16)</dd> 
<dt><b>-CS</b></dt> 
<dd>Start Chain size 1 M</dd> 
<dt><b>-ME</b></dt> 
<dd>Mega DB False</dd> 
<dt><b>-NI</b></dt> 
<dd>Do not dump *.index.b False</dd> 
<dt><b>-Sparse</b></dt> 
<dd>Make Sparse DB ('-' for no prefix) None/False</dd> 
<dt><b>-ht</b></dt> 
<dd>Homology template 1.0</dd> 
<dt><b>-hq</b></dt> 
<dd>Homology query 1.0</dd> 
<dt><b>-and</b></dt> 
<dd>Both homolgy thresholds has to be reached or</dd> 
<dt><b>-nbp</b></dt> 
<dd>No bias print False</dd> 
<dt><b>-v</b></dt> 
<dd>Version</dd> 
<dt><b>-h</b></dt> 
<dd>Shows this help message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Nilesh Patra for the Debian distribution and can be used for any other usage of the program.</p>
