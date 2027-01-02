---
title: "cif_values(1)"
name: "cif_values"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_values/"
description: "cif_values – read CIFs and print out requested tag values in a tabular form."
---

<p>cif_values – read CIFs and print out requested tag values in a tabular form.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_values --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Read CIFs and print out requested tag values in a tabular form.</p>
 <h2>OPTIONS</h2>
<p>-t, --tags _tag1,_tag2,_tag3</p>
<p>--tags &quot;_tag1 _tag2 _tag3&quot; <br/> Print out values of tags _tag1, _tag2, and _tag3; <br/> the specified tag list becomes a new list of printed tags.</p>

<p>-a, --add-tag _tag4 <br/> Add tag _tag4 to the list of printed tags.</p>

<p>-c, --clear-tags <br/> Clear the list of printed tags accumulated so far.</p>

<p>-h, --header <br/> Print out header with the names of selected tags at the <br/> beginning (default).</p>

<p>-h-, --no-header <br/> Do not print out any header.</p>

<p>-r, --replace-spaces <br/> Replace spaces into underscores (default).</p>

<p>-r-, --dont-replace-spaces, --no-replace-spaces <br/> Do not replace spaces into underscores (works <br/> satisfactory only when tabs are used as separators).</p>

<p>-s, --separator=&quot;, &quot; <br/> Use the specified string as a separator between tag <br/> values on a line.</p>

<p>-u, --uniquify-tags _tag1,_tag2 <br/> Print only unique values of specified tags, not the whole <br/> list of values.</p>

<p>--add-uniquified-tag _tag1 <br/> Add tag '_tag' to the uniquified tag list.</p>

<p>-u-, --dont-uniquify-tags, --no-uniquify-tags <br/> Print all values of all tags, do not uniquify any tags <br/> (default).</p>

<p>--tab-separator <br/> Use TAB character as a separator between tag values on <br/> a line (default).</p>

<p>--vseparator, --value-separator ',' <br/> Use the specified string to separate multiple values <br/> of a given tag (default: ',').</p>

<p>--treat-dots-as-underscores <br/> Convert all dots in tag names into underscores (default).</p>

<p>--dont-treat-dots-as-underscores, --no-treat-dots-as-underscores <br/> Leave original tags as they are.</p>

<p>--filename <br/> Print out full filename at the beginning of each line.</p>

<p>--fix-syntax-errors <br/> Try to fix those syntax errors in input CIFs that can be <br/> corrected unambiguously.</p>

<p>--no-fix-syntax-errors,</p>
<p>--dont-fix-syntax-errors <br/> Do not try to fix syntax errors in input CIFs (default).</p>

<p>--basename <br/> Print out basename of each file at the beginning of each <br/> line.</p>

<p>--no-filename <br/> Do not print file names (default).</p>

<p>--dataname <br/> Print out data block name at the beginning of each line <br/> (default).</p>

<p>--no-dataname <br/> Do not print data block names.</p>

<p>--use-perl-parser</p>
<p>--use-c-parser <br/> Specify parser to parse CIF files (default: C parser).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_values bugs using e-mail: cod-bugs@ibt.lt</p>
