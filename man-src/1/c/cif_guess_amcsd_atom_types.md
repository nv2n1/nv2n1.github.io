---
title: "cif_guess_AMCSD_atom_types(1)"
name: "cif_guess_amcsd_atom_types"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_guess_amcsd_atom_types/"
description: "cif_guess_AMCSD_atom_types – read the CIF file, assuming that it follows AMCSD atom naming conventions, and assign atom types and attached hydrogen counts as follows: - for 'Wat' atoms (with or without a number)..."
---

<p>cif_guess_AMCSD_atom_types – read the CIF file, assuming that it follows AMCSD atom naming conventions, and assign atom types and attached hydrogen counts as follows: - for 'Wat' atoms (with or without a number) assign atom type 'O' and hydrogen count 2. - for 'O-H' atoms assign atom type 'O' and hydrogen count 1. - for 'OH' atoms assign atom type 'O' and hydrogen count 0 (hydrogen atoms are usually given explicitly in such cases). - For other 'O[a-rt-z]' matching atoms, assign type 'O' and no attached hydrogens.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_guess_AMCSD_atom_types --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Read the CIF file, assuming that it follows AMCSD atom naming conventions, and assign atom types and attached hydrogen counts as follows:</p>
<p>- for 'Wat' atoms (with or without a number) assign atom type 'O' and hydrogen count 2.</p>
<p>- for 'O-H' atoms assign atom type 'O' and hydrogen count 1.</p>
<p>- for 'OH' atoms assign atom type 'O' and hydrogen count 0 (hydrogen atoms are usually given explicitly in such cases).</p>
<p>- For other 'O[a-rt-z]' matching atoms, assign type 'O' and no attached hydrogens.</p>
 <h2>OPTIONS</h2>
<p>--keep-tag-order <br/> Keep the original tag order in CIF file (default).</p>
<p>--sort-tags <br/> Reorder tags in CIF file according to COD.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_guess_AMCSD_atom_types bugs using e-mail: cod-bugs@ibt.lt</p>
