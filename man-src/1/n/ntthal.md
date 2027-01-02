---
title: "ntthal(1)"
name: "ntthal"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntthal/"
description: "ntthal – Provides Primer3's alignment functionality based on nearest-neighbor thermodynamical approach"
---

<p>ntthal – Provides Primer3's alignment functionality based on nearest-neighbor thermodynamical approach</p> <h2>DESCRIPTION</h2>
<p><b>ntthal</b> is analogous to <b>ntdpal</b>. Between two sequences, <b>ntthal</b> finds alignment/sec structure, that has the highest melting temperature. Ntthal is based on nearest-neighbor thermodynamical approach.</p> <h2>SYNOPSIS</h2>
<pre><code>ntthal OPTIONS oligo</code></pre><h2>OPTIONS</h2>
<p><b>-mv</b> monovalent_conc - concentration of monovalent cations in mM, by default 50 mM</p>
<p><b>-dv</b> divalent_conc - concentration of divalent cations in mM, by default 0 mM</p>
<p><b>-n</b> dNTP_conc - concentration of deoxynycleotide triphosphate in mM, by default 0 mM</p>
<p><b>-d</b> dna_conc - concentration of DNA strands in nM, by default 50 nM</p>
<p><b>-a</b> mode - alignment type, END1, END2, ANY and HAIRPIN, by default ANY (when duplex)</p>
<p><b>-t</b> temp - temperature at which duplex is calculated, by default 37C</p>
<p><b>-r</b> - causes the alignment NOT to be displayed on stderr, _only_ Tm is printed</p>
<p><b>-maxloop</b> size - the maximum size of secondary structures loops.</p>
<dl> 
 
<dd>Default is 30 (this is maximum allowed length, currently).</dd>
</dl>
<p><b>-path</b> &lt;path&gt; - the path to the thermodynamic parameter files</p>
<p><b>-s1</b> DNA_oligomer</p>
<p><b>-s2</b> DNA_oligomer</p> <h2>AUTHORS</h2>
<p>This manual page was created by Andreas Tille &lt;tille@debian.org&gt; using help2man for Debian but can be freely used for any other purpose</p>
