---
title: "cif_polymer_multiplicity(1)"
name: "cif_polymer_multiplicity"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_polymer_multiplicity/"
description: "cif_polymer_multiplicity – parse CIF file and print out multiplicity and dimensionality per each molecule. Input CIF files should represent labeled quotient graphs using data items from the topoCIF dictionary..."
---

<p>cif_polymer_multiplicity – parse CIF file and print out multiplicity and dimensionality per each molecule. Input CIF files should represent labeled quotient graphs using data items from the topoCIF dictionary: _topol_net.id, _topol_atom.atom_label, _topol_atom.node_id, _topol_link.node_id_1, _topol_link.node_id_2, _topol_link.translation_2_x, _topol_link.translation_2_y, _topol_link.translation_2_z.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_polymer_multiplicity [options] input.cif [input2.cif ...]</code></pre><h2>DESCRIPTION</h2>
<p>Parse CIF file and print out multiplicity and dimensionality per each molecule.</p>
<p>Input CIF files should represent labeled quotient graphs using data items from the topoCIF dictionary: _topol_net.id, _topol_atom.atom_label, _topol_atom.node_id, _topol_link.node_id_1, _topol_link.node_id_2, _topol_link.translation_2_x, _topol_link.translation_2_y, _topol_link.translation_2_z.</p>
 <h2>OPTIONS</h2>
<p>--debug <br/> Print some human-readable debug output.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_polymer_multiplicity bugs using e-mail: cod-bugs@ibt.lt</p>
