---
title: "qiime2lefse.py(1)"
name: "qiime2lefse-py"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qiime2lefse-py/"
description: "qiime2lefse.py – determine features of organisms, clades, taxonomic units, genes"
---

<p>qiime2lefse.py – determine features of organisms, clades, taxonomic units, genes</p> <h2>DESCRIPTION</h2>
<p>usage: qiime2lefse.py [-h] [--in [INPUT_FILE]] [--md [METADATA_FILE]]</p>
<dl> 
<dt>[--out [OUTPUT_FILE]] [-c class attribute]</dt> 
<dd>[-s subclass attribute] [-u subject attribute]</dd>
</dl>
<p>Script will convert QIIME TSV BIOM table for use with lefse. It is imperative that this table has taxa metadata associated with it named 'Consensus Lineage', this can be down with e.g. the follow biom convert script: <b>----</b> biom convert <b>-i</b> otu.biom <b>-o</b> otu.txt <b>--to-tsv</b> <b>--header-key</b> Taxonomy <b>--outputmetadata-id</b> 'Consensus Lineage'</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--in</b> [INPUT_FILE]</dt> 
<dd>the Qiime OTU table file [ stdin if not present ]</dd> 
<dt><b>--md</b> [METADATA_FILE]</dt> 
<dd>the Qiime OTU table file [ only OTU table without metadata if not present ]</dd> 
<dt><b>--out</b> [OUTPUT_FILE]</dt> 
<dd>the output file [stdout if not present]</dd> 
<dt><b>-c</b> class attribute</dt> 
<dd>the attribute to use as class</dd> 
<dt><b>-s</b> subclass attribute</dt> 
<dd>the attribute to use as subclass</dd> 
<dt><b>-u</b> subject attribute</dt> 
<dd>the attribute to use as subject</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
