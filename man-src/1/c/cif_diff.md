---
title: "cif_diff(1)"
name: "cif_diff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_diff/"
description: "cif_diff – parse two CIF files and compare their content"
---

<p>cif_diff – parse two CIF files and compare their content</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_diff --options input1.cif input2.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse two CIF files and compare their content</p>
 <h2>OPTIONS</h2>
<p>-t, --tags <br/> Whitespace- or comma-separated list of tags to compare. <br/> When present, only tags enumerated with this option are <br/> compared.</p>

<p>-a, --add-tag <br/> Add a tag to the list of compared tags.</p>

<p>-c, --clear-tags <br/> Clear the list of compared tags.</p>

<p>-f, --file-with-tags <br/> Specify a file with tags to be compared.</p>

<p>--compare-all-tags <br/> Compare all tags present in the compared files (default).</p>

<p>--no-compare, --exclude <br/> Whitespace- or comma-separated list of tags not to compare. <br/> When present, enumerated tags will be excluded from the <br/> comparison.</p>

<p>--compare-datablock-names</p>
<p>--dont-compare-datablock-names <br/> Also compare the names of CIF data blocks. Default: on.</p>

<p>--compare-numeric _cell_length_a <br/> Force numeric comparison for given tag.</p>

<p>--compare-string _cell_length_a <br/> Force string comparison for given tag.</p>

<p>--ignore-empty-values <br/> Ignore tags with empty values.</p>

<p>--no-ignore-empty-values</p>
<p>--dont-ignore-empty-values <br/> Take tags with empty values into comparison (default).</p>

<p>--no-left <br/> Do not print tags present in the left file only. <br/> Similar to 'comm -1'.</p>

<p>--no-right <br/> Do not print tags present in the right file only. <br/> Similar to 'comm -2'.</p>

<p>--no-common <br/> Do not print tags with the same values in both files.</p>

<p>--folding-width 72 <br/> Specify the length of the longest unfolded line.</p>

<p>--fold-long-fields</p>
<p>--dont-fold-long-fields <br/> Fold fields, longer than folding width. Default: on.</p>

<p>-L, -u <br/> Ignored options. Used to make this script usable <br/> as --diff-cmd for 'svn diff'.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_diff bugs using e-mail: cod-bugs@ibt.lt</p>
