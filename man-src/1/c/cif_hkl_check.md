---
title: "cif_hkl_check(1)"
name: "cif_hkl_check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_hkl_check/"
description: "cif_hkl_check – check the correspondence between CIF and diffraction data files, taking data block names, cell parameters, author lists and symmetry group names into account."
---

<p>cif_hkl_check – check the correspondence between CIF and diffraction data files, taking data block names, cell parameters, author lists and symmetry group names into account.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_hkl_check --options input.cif input.hkl input2.cif input2.hkl input*.{cif,hkl}</code></pre><h2>DESCRIPTION</h2>
<p>Check the correspondence between CIF and diffraction data files, taking data block names, cell parameters, author lists and symmetry group names into account.</p>
 <h2>OPTIONS</h2>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_hkl_check bugs using e-mail: cod-bugs@ibt.lt</p>
