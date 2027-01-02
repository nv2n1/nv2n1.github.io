---
title: "cif_bounding_box(1)"
name: "cif_bounding_box"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_bounding_box/"
description: "cif_bounding_box – transform non-crystal CIF file (missing cell parameters and symmetry information, Cartesian coordinates are given instead of fractional) into a crystal description."
---

<p>cif_bounding_box – transform non-crystal CIF file (missing cell parameters and symmetry information, Cartesian coordinates are given instead of fractional) into a crystal description.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_bounding_box --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Transform non-crystal CIF file (missing cell parameters and symmetry information, Cartesian coordinates are given instead of fractional) into a crystal description.</p>
 <h2>OPTIONS</h2>
<p>--margin-x, --margin-y, --margin-z 6 <br/> Set margins in x, y and z directions <br/> (default: 5 angstroms).</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_bounding_box bugs using e-mail: cod-bugs@ibt.lt</p>
