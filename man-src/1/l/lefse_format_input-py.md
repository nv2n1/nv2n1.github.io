---
title: "lefse_format_input.py(1)"
name: "lefse_format_input-py"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lefse_format_input-py/"
description: "lefse_format_input.py – determine features of organisms, clades, taxonomic units, genes"
---

<p>lefse_format_input.py – determine features of organisms, clades, taxonomic units, genes</p> <h2>DESCRIPTION</h2>
<p>usage: lefse_format_input.py [-h] [--output_table OUTPUT_TABLE] [-f {c,r}]</p>
<dl> 
<dt>[-c [1..n_feats]] [-s [1..n_feats]] [-o float]</dt> 
<dd>[-u [1..n_feats]] [-m {f,s}] [-n int] [-biom_c BIOM_CLASS] [-biom_s BIOM_SUBCLASS] INPUT_FILE OUTPUT_FILE</dd>
</dl>
<p>LEfSe formatting modules</p> <h3>positional arguments:</h3>
<dl> 
<dt>INPUT_FILE</dt> 
<dd>the input file, feature hierarchical level can be specified with | or . and those symbols must not be present for other reasons in the input file.</dd> 
<dt>OUTPUT_FILE</dt> 
<dd>the output file containing the data for LEfSe</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--output_table</b> OUTPUT_TABLE</dt> 
<dd>the formatted table in txt format</dd> 
<dt><b>-f</b> {c,r}</dt> 
<dd>set whether the features are on rows (default) or on columns</dd> 
<dt><b>-c</b> [1..n_feats]</dt> 
<dd>set which feature use as class (default 1)</dd> 
<dt><b>-s</b> [1..n_feats]</dt> 
<dd>set which feature use as subclass (default <b>-1</b> meaning no subclass)</dd> 
<dt><b>-o</b> float</dt> 
<dd>set the normalization value (default <b>-1</b>.0 meaning no normalization)</dd> 
<dt><b>-u</b> [1..n_feats]</dt> 
<dd>set which feature use as subject (default <b>-1</b> meaning no subject)</dd> 
<dt><b>-m</b> {f,s}</dt> 
<dd>set the policy to adopt with missing values: f removes the features with missing values, s removes samples with missing values (default f)</dd> 
<dt><b>-n</b> int</dt> 
<dd>set the minimum cardinality of each subclass (subclasses with low cardinalities will be grouped together, if the cardinality is still low, no pairwise comparison will be performed with them)</dd> 
<dt><b>-biom_c</b> BIOM_CLASS</dt> 
<dd>For biom input files: Set which feature use as class</dd> 
<dt><b>-biom_s</b> BIOM_SUBCLASS</dt> 
<dd>For biom input files: set which feature use as subclass</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
