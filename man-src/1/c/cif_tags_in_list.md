---
title: "cif_tags_in_list(1)"
name: "cif_tags_in_list"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_tags_in_list/"
description: "cif_tags_in_list – parse a DDL1 CIF dictionary file and generate a list of tags with additional information about their loop constraints. The first column signals whether the tag must be declared in a looped list (..."
---

<p>cif_tags_in_list – parse a DDL1 CIF dictionary file and generate a list of tags with additional information about their loop constraints. The first column signals whether the tag must be declared in a looped list ( '0' -- no, '1' -- 'yes', 2 -- 'both'), the second column signals whether the tag must be present in the loop structure containing other items of the designated _category, ( '0' -- no, '1' -- yes) and the third column is the tag name itself.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_tags_in_list --options input1.dic input*.dic</code></pre><h2>DESCRIPTION</h2>
<p>Parse a DDL1 CIF dictionary file and generate a list of tags with additional information about their loop constraints. The first column signals whether the tag must be declared in a looped list ( '0' -- no, '1' -- 'yes', 2 -- 'both'), the second column signals whether the tag must be present in the loop structure containing other items of the designated _category, ( '0' -- no, '1' -- yes) and the third column is the tag name itself.</p>
 <h2>OPTIONS</h2>
<p>--exclude-category-names <br/> Exclude categories from the output.</p>
<p>--no-exclude-category-names <br/> Include categories in the output (default).</p>

<p>--use-perl-parser <br/> Use development CIF parser written in Perl.</p>
<p>--use-c-parser <br/> Use faster C/Yacc CIF parser (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_tags_in_list bugs using e-mail: cod-bugs@ibt.lt</p>
