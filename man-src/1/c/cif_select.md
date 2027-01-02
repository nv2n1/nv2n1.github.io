---
title: "cif_select(1)"
name: "cif_select"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_select/"
description: "cif_select – read CIFs and print out selected tags with their values."
---

<p>cif_select – read CIFs and print out selected tags with their values.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_select --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Read CIFs and print out selected tags with their values.</p>
 <h2>OPTIONS</h2>
<p>-t, --tags _tag1,_tag2,_tag3</p>
<p>--tags &quot;_tag1 _tag2 _tag3&quot; <br/> Print out values of tags _tag1, _tag2, and _tag3; <br/> the specified tag list becomes a new list of printed tags.</p>

<p>-a, --add-tag _tag4 <br/> Add tag _tag4 to the list of printed tags.</p>

<p>-f, --file-with-tags tag.lst <br/> Read tags to be extracted from the file 'tag.lst'. <br/> Comments (lines starting with '#') in 'tag.lst' are <br/> ignored.</p>

<p>-c, --clear-tags <br/> Clear the list of printed data items accumulated so far.</p>

<p>--invert <br/> Invert the sense of selection. Exclude values of <br/> the data items from the supplied list.</p>

<p>--treat-dots-as-underscores <br/> Convert all dots in data names into underscores.</p>

<p>--dont-treat-dots-as-underscores, --no-treat-dots-as-underscores <br/> Leave original data names as they are (default).</p>

<p>--tabular, --output-tabular <br/> Output selected data names and their values in tabular <br/> format.</p>
<p>--cif, --output-cif <br/> Output selected data names and their values in CIF <br/> format (default).</p>

<p>--one-data-item-per-row <br/> Print values of each data item in its own line (row) <br/> in tabular format:</p>
<p> <br/> &lt;data block name&gt; &lt;data name&gt; &lt;value&gt; &lt;value&gt; ... &lt;value&gt;</p>
<p> <br/> Default with --output-tabular.</p>
<p>--one-data-item-per-column <br/> Print values of each data item in its own column <br/> in tabular format:</p>
<p> <br/> &lt;data block name&gt; &lt;data block name&gt; ... <br/> &lt;data name&gt; &lt;data name&gt; ... <br/> &lt;value&gt; &lt;value&gt; ...</p>
<p> <br/> Requires --output-tabular. Only available if all <br/> of the selected data items have the same number <br/> of values.</p>

<p>--canonicalize-tag-names <br/> Output data names in the canonical form.</p>
<p>--dont-canonicalize-tag-names, --no-canonicalize-tag-names <br/> Output data names as they are given in original file(s) <br/> (default).</p>

<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_select bugs using e-mail: cod-bugs@ibt.lt</p>
