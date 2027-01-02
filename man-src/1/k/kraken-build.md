---
title: "kraken-build(1)"
name: "kraken-build"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kraken-build/"
description: "kraken-build – assigning taxonomic labels to short DNA sequences"
---

<p>kraken-build – assigning taxonomic labels to short DNA sequences</p> <h2>SYNOPSIS</h2>
<pre><code>kraken-build [task option] [options]</code></pre><h2>DESCRIPTION</h2> <h3>Task options (exactly one must be selected):</h3>
<dl> 
<dt><b>--download-taxonomy</b></dt> 
<dd>Download NCBI taxonomic information</dd> 
<dt><b>--download-library</b> TYPE</dt> 
<dd>Download partial library (TYPE = one of &quot;bacteria&quot;, &quot;plasmids&quot;, &quot;viruses&quot;, &quot;human&quot;)</dd> 
<dt><b>--add-to-library</b> FILE</dt> 
<dd>Add FILE to library</dd> 
<dt><b>--build</b></dt> 
<dd>Create DB from library (requires taxonomy d/l'ed and at least one file in library)</dd> 
<dt><b>--rebuild</b></dt> 
<dd>Create DB from library like <b>--build</b>, but remove existing non-library/taxonomy files before build</dd> 
<dt><b>--clean</b></dt> 
<dd>Remove unneeded files from a built database</dd> 
<dt><b>--shrink</b> NEW_CT</dt> 
<dd>Shrink an existing DB to have only NEW_CT k-mers</dd> 
<dt><b>--standard</b></dt> 
<dd>Download and create default database</dd> 
<dt><b>--upgrade</b></dt> 
<dd>Upgrade an existing older database to use scrambled minimizer ordering (see README for details)</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--db</b> NAME</dt> 
<dd>Kraken DB/library name (mandatory except for <b>--help</b>/--version)</dd> 
<dt><b>--threads</b> #</dt> 
<dd>Number of threads (def: 1)</dd> 
<dt><b>--new-db</b> NAME</dt> 
<dd>New Kraken DB name (shrink task only; mandatory for shrink task)</dd> 
<dt><b>--kmer-len</b> NUM</dt> 
<dd>K-mer length in bp (build/shrink tasks only; def: 31)</dd> 
<dt><b>--minimizer-len</b> NUM</dt> 
<dd>Minimizer length in bp (build/shrink tasks only; def: 15)</dd> 
<dt><b>--jellyfish-hash-size</b> STR</dt> 
<dd>Pass a specific hash size argument to jellyfish when building database (build task only)</dd> 
<dt><b>--max-db-size</b> SIZE</dt> 
<dd>Shrink the DB before full build, making sure database and index together use &lt;= SIZE gigabytes (build task only)</dd> 
<dt><b>--shrink-block-offset</b> NUM</dt> 
<dd>When shrinking, select the k-mer that is NUM positions from the end of a block of k-mers (default: 1)</dd> 
<dt><b>--work-on-disk</b></dt> 
<dd>Perform most operations on disk rather than in RAM (will slow down build in most cases)</dd>
</dl>
