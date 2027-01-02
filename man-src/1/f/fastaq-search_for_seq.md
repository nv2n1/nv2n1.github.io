---
title: "fastaq-search_for_seq(1)"
name: "fastaq-search_for_seq"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-search_for_seq/"
description: "fastaq_search_for_seq – Find all exact matches to a string (and its reverse complement)"
---

<p>fastaq_search_for_seq – Find all exact matches to a string (and its reverse complement)</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_search_for_seq [options] &lt;infile&gt; &lt;outfile&gt; &lt;search_string&gt;</p>
<p>Searches for an exact match on a given string and its reverse complement, in every sequence of input sequence file. Case insensitive. Guaranteed to find all hits</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file</dd> 
<dt>outfile</dt> 
<dd>Name of outputfile. Tab-delimited output: sequence name, position, strand</dd> 
<dt>search_string</dt> 
<dd>String to search for in the sequences</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
