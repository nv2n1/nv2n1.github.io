---
title: "cif_set_value(1)"
name: "cif_set_value"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_set_value/"
description: "cif_set_value – set specified CIF data items to the given values."
---

<p>cif_set_value – set specified CIF data items to the given values.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_set_value --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Set specified CIF data items to the given values.</p>
 <h2>OPTIONS</h2>
<p>-t, --tag _atom_site_occupancy <br/> Specify which data item to set.</p>
<p>-v, --value 1.0 <br/> Specify a new value for that data item.</p>

<p>--add-tag <br/> If the given data item does not exist in a data <br/> block, add it with the specified value.</p>
<p>--no-add-tag <br/> Only overwrite already existing data items, do not <br/> add new ones (default).</p>

<p>--use-perl-parser</p>
<p>--use-c-parser <br/> Specify parser to parse CIF files (default: C parser).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_set_value bugs using e-mail: cod-bugs@ibt.lt</p>
