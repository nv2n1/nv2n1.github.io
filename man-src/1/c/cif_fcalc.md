---
title: "cif_Fcalc(1)"
name: "cif_fcalc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_fcalc/"
description: "cif_Fcalc – compute the structure factors from CIF files."
---

<p>cif_Fcalc – compute the structure factors from CIF files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_Fcalc --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Compute the structure factors from CIF files.</p>
 <h2>OPTIONS</h2>
<p>--max-Fhkl-number <br/> Selection of sorted (numerically and Friedel's law) <br/> Fhkl number.</p>
<p>--external_CR_table <br/> Use Cromer Mann coefficients from external <br/> source: table 6.1.1.4.</p>
<p>--max-resolution <br/> Selection of resolution.</p>
<p>--isotropic-Tf <br/> Use isotropic temperature factor for structure <br/> factor calculations.</p>
<p>--Miller-indexes &quot;5 6 7 -1 2 -6&quot; <br/> Provide limits on the Miller indices <br/> (hmax, hmin, kmax, kmin, lmax, lmin). <br/> Default: '10 -10 10 -10 10 -10'.</p>
<p>--get-hkl-data <br/> Providing of a path to COD file which contains <br/> hkl data.</p>

<p>--use-perl-parser <br/> Use development CIF parser written in Perl.</p>
<p>--use-c-parser <br/> Use faster C/Yacc CIF parser (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_Fcalc bugs using e-mail: cod-bugs@ibt.lt</p>
