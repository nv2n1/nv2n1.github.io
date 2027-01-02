---
title: "cif_find_symmetry(1)"
name: "cif_find_symmetry"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_find_symmetry/"
description: "cif_find_symmetry – find the symmetry of the atoms in the unit cell of a CIF crystal structure. In order to obtain correct results most of the time, all atoms of the unit cell should be present in the input. This can..."
---

<p>cif_find_symmetry – find the symmetry of the atoms in the unit cell of a CIF crystal structure. In order to obtain correct results most of the time, all atoms of the unit cell should be present in the input. This can be achieved by using cif_p1 or similar programs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_find_symmetry --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Find the symmetry of the atoms in the unit cell of a CIF crystal structure. In order to obtain correct results most of the time, all atoms of the unit cell should be present in the input. This can be achieved by using cif_p1 or similar programs.</p>
 <h2>OPTIONS</h2>
<p>--precision 1e-5,</p>
<p>--symmetry-precision 1e-5 <br/> Tolerance of distance between atomic positions and between <br/> lengths of lattice vectors to be tolerated in the symmetry <br/> finding (default: 1e-5).</p>

<p>--use-spglib <br/> Use spglib for symmetry search. Currently, spglib is <br/> the only implemented method.</p>

<p>-F, --float-format &quot;%.12g&quot; <br/> Specify format to print out floating point numbers.</p>

<p>--dump-symmetry-dataset <br/> Suppress regular output and dump symmetry data structure, <br/> as returned from spglib.</p>

<p>--dont-dump-symmetry-dataset,</p>
<p>--no-dump-symmetry-dataset <br/> Produce regular output.</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_find_symmetry bugs using e-mail: cod-bugs@ibt.lt</p>
