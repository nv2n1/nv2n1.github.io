---
title: "kraken2-build(1)"
name: "kraken2-build"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kraken2-build/"
description: "kraken2-build – assigning taxonomic labels to short DNA sequences"
---

<p>kraken2-build – assigning taxonomic labels to short DNA sequences</p> <h2>SYNOPSIS</h2>
<pre><code>kraken2-build [task option] [options]</code></pre><h2>DESCRIPTION</h2> <h3>Task options (exactly one must be selected):</h3>
<dl> 
<dt><b>--download-taxonomy</b></dt> 
<dd>Download NCBI taxonomic information</dd> 
<dt><b>--download-library</b> TYPE</dt> 
<dd>Download partial library (TYPE = one of &quot;archaea&quot;, &quot;bacteria&quot;, &quot;plasmid&quot;, &quot;viral&quot;, &quot;human&quot;, &quot;fungi&quot;, &quot;plant&quot;, &quot;protozoa&quot;, &quot;nr&quot;, &quot;nt&quot;, &quot;env_nr&quot;, &quot;env_nt&quot;, &quot;UniVec&quot;, &quot;UniVec_Core&quot;)</dd> 
<dt><b>--special</b> TYPE</dt> 
<dd>Download and build a special database (TYPE = one of &quot;greengenes&quot;, &quot;silva&quot;, &quot;rdp&quot;)</dd> 
<dt><b>--add-to-library</b> FILE</dt> 
<dd>Add FILE to library</dd> 
<dt><b>--build</b></dt> 
<dd>Create DB from library (requires taxonomy d/l'ed and at least one file in library)</dd> 
<dt><b>--clean</b></dt> 
<dd>Remove unneeded files from a built database</dd> 
<dt><b>--standard</b></dt> 
<dd>Download and build default database</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--db</b> NAME</dt> 
<dd>Kraken 2 DB/library name (mandatory except for <b>--help</b>/--version)</dd> 
<dt><b>--threads</b> #</dt> 
<dd>Number of threads (def: 1)</dd> 
<dt><b>--kmer-len</b> NUM</dt> 
<dd>K-mer length in bp/aa (build task only; def: 35 nt, 15 aa)</dd> 
<dt><b>--minimizer-len</b> NUM</dt> 
<dd>Minimizer length in bp/aa (build task only; def: 31 nt, 15 aa)</dd> 
<dt><b>--minimizer-spaces</b> NUM</dt> 
<dd>Number of characters in minimizer that are ignored in comparisons (build task only; def: 6 nt, 0 aa)</dd> 
<dt><b>--protein</b></dt> 
<dd>Build a protein database for translated search</dd> 
<dt><b>--no-masking</b></dt> 
<dd>Used with <b>--standard</b>/--download-library/ <b>--add-to-library</b> to avoid masking low-complexity sequences prior to building; masking requires dustmasker or segmasker to be installed in PATH, which some users might not have.</dd> 
<dt><b>--max-db-size</b> NUM</dt> 
<dd>Maximum number of bytes for Kraken 2 hash table; if the estimator determines more would normally be needed, the reference library will be downsampled to fit. (Used with <b>--build</b>/--standard/--special)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
