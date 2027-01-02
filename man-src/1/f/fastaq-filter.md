---
title: "fastaq-filter(1)"
name: "fastaq-filter"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-filter/"
description: "fastaq_filter – Filter sequences to get a subset of them"
---

<p>fastaq_filter – Filter sequences to get a subset of them</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_filter [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Filters a sequence file by sequence length and/or by name matching a regular expression</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file to be filtered</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--min_length</b> INT</dt> 
<dd>Minimum length of sequence to keep [0]</dd> 
<dt><b>--max_length</b> INT</dt> 
<dd>Maximum length of sequence to keep [inf]</dd> 
<dt><b>--regex</b> REGEX</dt> 
<dd>If given, only reads with a name matching the regular expression will be kept</dd> 
<dt><b>--ids_file</b> FILENAME</dt> 
<dd>If given, only reads whose ID is in th given file will be used. One ID per line of file.</dd> 
<dt><b>-v</b>, <b>--invert</b></dt> 
<dd>Only keep sequences that do not match the filters</dd>
</dl> <h3>Mate file for read pairs options:</h3>
<dl> 
<dt><b>--mate_in</b> FILENAME</dt> 
<dd>Name of mates input file. If used, must also provide <b>--mate_out</b></dd> 
<dt><b>--mate_out</b> FILENAME</dt> 
<dd>Name of mates output file</dd> 
<dt><b>--both_mates_pass</b></dt> 
<dd>By default, if either mate passes filter, then both reads output. Use this flag to require that both reads of a pair pass the filter</dd>
</dl>
