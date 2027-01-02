---
title: "oligotm(1)"
name: "oligotm"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oligotm/"
description: "oligotm – Prints oligo's melting temperature on stdout"
---

<p>oligotm – Prints oligo's melting temperature on stdout</p> <h2>SYNOPSIS</h2>
<p>oligotm [OPTIONS] {oligo}</p><p>where oligo is a DNA sequence of between 2 and 36 bases</p><h2>DESCRIPTION</h2>
<p><b>oligotm</b> prints the melting temperature of a given deoxyribonucleotide on the standard output. It is part of the oligotm library.</p> <h2>OPTIONS</h2>
<p><b>-mv</b> <i>monovalent_conc</i></p>
<p>Concentration of monovalent cations in mM, by default 50 mM.</p>
<p><b>-dv</b> <i>divalent_conc</i></p>
<p>Concentration of divalent cations in mM, by default 0 mM.</p>
<p><b>-n</b> <i>dNTP_conc</i></p>
<p>Concentration of deoxynucleotide triphosphate in mM, by default 0 mM.</p>
<p><b>-d</b> <i>dna_conc</i></p>
<p>Concentration of DNA strands in nM, by default 50 nM.</p>
<p><b>-tp</b> <i>[0|1]</i></p>
<p>Specifies the table of thermodynamic parameters and the method of melting temperature calculation:</p>
<p>•<i>0</i> Breslauer et al., 1986 and Rychlik et al., 1990 (used by primer3 up to and including release 1.1.0). This is the default, but <i>not</i> the recommended value.</p>

<p>•<i>1</i> Use nearest neighbor parameter from SantaLucia 1998. <i>This is the recommended value</i>.</p> <p><b>-sc</b> <i>[0..2]</i></p>
<p>Specifies salt correction formula for the melting temperature calculation:</p>
<p>•<i>0</i> Schildkraut and Lifson 1965, used by primer3 up to and including release 1.1.0. This is the default, but <i>not</i> the recommended value.</p>

<p>•<i>1</i> SantaLucia 1998. <i>This is the recommended value</i>.</p>

<p>•<i>2</i> Owczarzy et al., 2004.</p> <p><b>-i</b></p>
<p>prints references to publications which were used for thermodynamic calculations.</p> <h2>REFERENCE</h2>
<p>Please cite Rozen, S., Skaletsky, H. &quot;Primer3 on the WWW for general users and for biologist programmers.&quot; In S. Krawetz and S. Misener, eds. Bioinformatics Methods and Protocols in the series Methods in Molecular Biology. Humana Press, Totowa, NJ, 2000, pages 365-386.</p> <h2>SEE ALSO</h2>
<p><b>primer3_core</b>(1) <b>ntdpal</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996,1997,1998,1999,2000,2001,2004,2006,2007,2008 Whitehead Institute for Biomedical Research, Steve Rozen (http://jura.wi.mit.edu/rozen), Helen Skaletsky <br/>
</p>
<p>All rights reserved. On Debian-based systems, please consult /usr/share/doc/primer3/copyright to read the licence of oligotm.</p>
<p>This manual page was written by Charles Plessy &lt;plessy@debian.org&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the same terms as oligotm itself.</p>
