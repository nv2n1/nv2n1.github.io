---
title: "idseq-bench-score(1)"
name: "idseq-bench-score"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idseq-bench-score/"
description: "idseq-bench-score – Score benchmark samples based on answer key"
---

<p>idseq-bench-score – Score benchmark samples based on answer key</p> <h2>SYNOPSIS</h2>
<pre><code>idseq-bench-score [-h] [-o OUTPUT_FILE] [-t [TRUTH_FILES [TRUTH_FILES ...]]] [-e ENV] [-p LOCAL_PATH] [--mono-aupr] project_id sample_id pipeline_version</code></pre><h2>DESCRIPTION</h2>
<p>Score benchmark samples based on answer key (against key encode in fastq read IDs for IDseq Bench samples or against a provided answer key).</p> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>project_id</dt> 
<dd>ID of the project</dd> 
<dt>sample_id</dt> 
<dd>ID of the sample</dd> 
<dt>pipeline_version</dt> 
<dd>Pipeline version to retrieve: &lt;major&gt;.&lt;minor&gt;</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b> OUTPUT_FILE, <b>--output-file</b> OUTPUT_FILE</dt> 
<dd>Path of output file to write the results to (if not set results are written to stdout)</dd> 
<dt><b>-t</b> [TRUTH_FILES [TRUTH_FILES ...]], <b>--truth_files</b> [TRUTH_FILES [TRUTH_FILES ...]]</dt> 
<dd>Space separated list of truth files. Truth files are TSV files with the fields &lt;tax_id, absolute abundance, relative abundance, rank, tax_name&gt;</dd> 
<dt><b>-e</b> ENV, <b>--env</b> ENV</dt> 
<dd>String name of environment in which sample exists; options are: prod (default), staging</dd> 
<dt><b>-p</b> LOCAL_PATH, <b>--local-path</b> LOCAL_PATH</dt> 
<dd>Root of local path where IDseq files are stored. Must follow the same structure to store files as IDseq</dd> 
<dt><b>--mono-aupr</b></dt> 
<dd>Computed adjusted AUPR by forcing the precision/recall curve to be monotonic decreasing</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
