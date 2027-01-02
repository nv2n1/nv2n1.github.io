---
title: "cif_symop_apply(1)"
name: "cif_symop_apply"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_symop_apply/"
description: "cif_symop_apply – apply symmetry operator(s) to all atoms in a CIF."
---

<p>cif_symop_apply – apply symmetry operator(s) to all atoms in a CIF.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_symop_apply --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Apply symmetry operator(s) to all atoms in a CIF.</p>
 <h2>OPTIONS</h2>
<p>-s, --symop, --symmetry-operator -x,-y,z <br/> Apply the specified symmetry operator.</p>

<p>-a, --add-symop, --add-symmetry-operator -x,-y,z <br/> Add the specified symmetry operator to the applied <br/> operator list.</p>

<p>--use-perl-parser <br/> Use development CIF parser written in Perl.</p>
<p>--use-c-parser <br/> Use faster C/Yacc CIF parser. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_symop_apply bugs using e-mail: cod-bugs@ibt.lt</p>
