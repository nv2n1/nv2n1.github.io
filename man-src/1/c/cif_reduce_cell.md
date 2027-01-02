---
title: "cif_reduce_cell(1)"
name: "cif_reduce_cell"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_reduce_cell/"
description: "cif_reduce_cell – perform reductions of the unit cell using different algorithms."
---

<p>cif_reduce_cell – perform reductions of the unit cell using different algorithms.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_reduce_cell --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Perform reductions of the unit cell using different algorithms.</p>
 <h2>OPTIONS</h2>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>-F, --float-format &quot;%15.12f&quot; <br/> Specify format to print out floating point numbers.</p>

<p>-C, --cell-format &quot;%15.12f&quot; <br/> Specify format to print out floating point numbers for <br/> atomic coordinates.</p>

<p>-e, --epsilon 1E-6 <br/> Tolerance to compare cell parameter equality in cell <br/> reductions.</p>

<p>--debug, --no-debug <br/> Turn on/off the debug prints of reduction algorithm. <br/> Default: off.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_reduce_cell bugs using e-mail: cod-bugs@ibt.lt</p>
