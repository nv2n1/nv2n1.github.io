---
title: "cif_sort_atoms(1)"
name: "cif_sort_atoms"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_sort_atoms/"
description: "cif_sort_atoms – sort atoms in a CIF file in given order. Accepts more than one sorting criterion."
---

<p>cif_sort_atoms – sort atoms in a CIF file in given order. Accepts more than one sorting criterion.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_sort_atoms --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Sort atoms in a CIF file in given order. Accepts more than one sorting criterion.</p>
 <h2>OPTIONS</h2>
<p>-l, --lexicographic <br/> Sort by lexicographic order (default).</p>
<p>-Z, --atomic-number <br/> Sort by atomic number.</p>
<p>--ascending-numerical _atom_site_occupancy <br/> Sort by values of CIF data item in ascending numerical <br/> order.</p>
<p>--descending-numerical _atom_site_occupancy <br/> Sort by values of CIF data item in descending numerical <br/> order.</p>
<p>--ascending-lexical _atom_site_label <br/> Sort by values of CIF data item in ascending lexical <br/> order.</p>
<p>--descending-lexical _atom_site_label <br/> Sort by values of CIF data item in descending lexical <br/> order.</p>

<p>-r, --reverse <br/> Reverse the ordering.</p>

<p>--order-child-loops <br/> Also order loops with data items referencing <br/> '_atom_site_label'.</p>
<p>--no-order-child-loops <br/> Preserve the original order of loops with data items <br/> referencing '_atom_site_label' (default).</p>

<p>--record-original-order <br/> Record the original atom order.</p>
<p>--no-record-original-order <br/> Do not record the original atom order (default).</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_sort_atoms bugs using e-mail: cod-bugs@ibt.lt</p>
