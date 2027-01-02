---
title: "cif_reformat_uppercase_author_names(1)"
name: "cif_reformat_uppercase_author_names"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_reformat_uppercase_author_names/"
description: "cif_reformat_uppercase_author_names – parse a CIF file, reformat author names in AMCSD convention into COD format."
---

<p>cif_reformat_uppercase_author_names – parse a CIF file, reformat author names in AMCSD convention into COD format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_reformat_uppercase_author_names --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file, reformat author names in AMCSD convention into COD format.</p>
 <h2>OPTIONS</h2>
<p>--keep-tag-order <br/> Keep the original tag order in CIF file (default).</p>
<p>--sort-tags <br/> Reorder tags in CIF file according to COD.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_reformat_uppercase_author_names bugs using e-mail: cod-bugs@ibt.lt</p>
