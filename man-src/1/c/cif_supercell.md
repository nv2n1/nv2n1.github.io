---
title: "cif_supercell(1)"
name: "cif_supercell"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_supercell/"
description: "cif_supercell – generate a supercell from the input CIF file."
---

<p>cif_supercell – generate a supercell from the input CIF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_supercell --options input.cif inputs*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Generate a supercell from the input CIF file.</p>
 <h2>OPTIONS</h2>
<p>--span -1:1,-1:1,-1:1 <br/> Specify the span of the supercell. <br/> Default: &quot;-1:1,-1:1,-1:1&quot;.</p>

<p>--randomise-disorder <br/> Select random disorder groups for each assembly, <br/> independently for each cell in a supercell.</p>
<p>--no-randomise-disorder <br/> Output disorder as given in the original input. <br/> Default.</p>

<p>--random-seed 123456 <br/> Use the provided seed to initialise the random <br/> number generator. Use &quot;&quot; (empty string) as a seed <br/> to revert back to the default seed.</p>

<p>--force <br/> Force processing of non-P1 structures.</p>
<p>--no-force <br/> Do not force (refuse to process) non-P1 structures. <br/> Default.</p>

<p>--use-c-parser <br/> Use the faster C parser for parsing CIFs. Default.</p>
<p>--use-perl-parser <br/> Use the Perl parser for parsing CIFs.</p>
<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_supercell bugs using e-mail: cod-bugs@ibt.lt</p>
