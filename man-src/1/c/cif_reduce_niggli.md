---
title: "cif_reduce_Niggli(1)"
name: "cif_reduce_niggli"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_reduce_niggli/"
description: "cif_reduce_Niggli – perform Niggli cell reduction of CIF files."
---

<p>cif_reduce_Niggli – perform Niggli cell reduction of CIF files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_reduce_Niggli --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Perform Niggli cell reduction of CIF files.</p>
 <h2>OPTIONS</h2>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing.</p>

<p>--compute-symops <br/> Apply basis change to symmetry operators. Not all <br/> lattices are processed correctly, thus this option <br/> is experimental only and is turned off by default.</p>

<p>--debug, --no-debug <br/> Turn on/off the debug prints of reduction algorithm. <br/> Default: off.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_reduce_Niggli bugs using e-mail: cod-bugs@ibt.lt</p>
