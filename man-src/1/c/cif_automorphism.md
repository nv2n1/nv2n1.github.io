---
title: "cif_automorphism(1)"
name: "cif_automorphism"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_automorphism/"
description: "cif_automorphism – find automorphism orbits in CIF files."
---

<p>cif_automorphism – find automorphism orbits in CIF files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_automorphism --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Find automorphism orbits in CIF files.</p>
 <h2>OPTIONS</h2>
<p>--ignore-hydrogens <br/> Do not consider hydrogen atoms in automorphism <br/> detection.</p>
<p>--no-ignore-hydrogens <br/> Take hydrogen atoms into consideration when searching <br/> for automorphisms (default).</p>

<p>--print-atom-site-type-symbol <br/> Output assumed atom chemical types as values of <br/> '_atom_site_type_symbol', if this data item is not <br/> used.</p>
<p>--no-print-atom-site-type-symbol <br/> Do not output assumed atom chemical types as values <br/> of '_atom_site_type_symbol' (default).</p>

<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_automorphism bugs using e-mail: cod-bugs@ibt.lt</p>
