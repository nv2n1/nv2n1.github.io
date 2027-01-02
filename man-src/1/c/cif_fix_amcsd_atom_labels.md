---
title: "cif_fix_AMCSD_atom_labels(1)"
name: "cif_fix_amcsd_atom_labels"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_fix_amcsd_atom_labels/"
description: "cif_fix_AMCSD_atom_labels – read the CIF file, assuming that it follows AMCSD atom naming conventions, and correct duplicated _atom_site_label and _atom_site_aniso_label values."
---

<p>cif_fix_AMCSD_atom_labels – read the CIF file, assuming that it follows AMCSD atom naming conventions, and correct duplicated _atom_site_label and _atom_site_aniso_label values.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_fix_AMCSD_atom_labels --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Read the CIF file, assuming that it follows AMCSD atom naming conventions, and correct duplicated _atom_site_label and _atom_site_aniso_label values.</p>
 <h2>OPTIONS</h2>
<p>--keep-tag-order <br/> Keep the original tag order in CIF file (default).</p>
<p>--sort-tags <br/> Reorder tags in CIF file according to COD.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_fix_AMCSD_atom_labels bugs using e-mail: cod-bugs@ibt.lt</p>
