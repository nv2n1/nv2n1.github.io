---
title: "ntdpal(1)"
name: "ntdpal"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntdpal/"
description: "ntdpal – Provides Primer3's alignment functionality"
---

<p>ntdpal – Provides Primer3's alignment functionality</p> <h2>SYNOPSIS</h2>
<pre><code>ntdpal [-g gval] [-l lval] [-m mval] [-f1, f2, f3] [-p] [-s] [-e] {seq1} {seq2} {mode}</code></pre><h2>DESCRIPTION</h2>
<p>Ntdpal (NucleoTide Dynamic Programming ALignment) is a stand-alone program that provides Primer3's alignment functionality (local, a.k.a. Smith-Waterman, global, a.k.a. Needleman-Wunsch, plus &quot;half global&quot;).</p> <h2>OPTIONS</h2>
<p><b>-g</b> <i>gval</i></p>
<p><i>gval</i> is a (positive) float (.01 precision) specifying penalty for creating a gap respectively (the penalties are subtracted from the output score)</p>
<p><b>-l</b> <i>val</i></p>
<p><i>lval</i> is a (positive) float (.01 precision) specifying penalty for lengthening a gap respectively (the penalties are subtracted from the output score)</p>
<p><b>-a</b></p>
<p>Causes the scoring matrix to be modified by dpal_set_ambiguity_codes.</p>
<p><b>-e</b></p>
<p>Causes the end position of the alignment in both sequences to be printed. Do not confuse with the 'e' <i>mode</i>.</p>
<p><b>-f1, -f2, -f3</b></p>
<p>Force specific implementations. -f2 forces use an implementation that might provide more informative error messages, possibly at the expense of some speed.</p>
<p><b>-h</b></p>
<p>Use a different scoring matrix: G and C matches = 3, A and T = 2, and mismatches = -0.5. (The default scoring matrix assigns 1 to a match, and -1 to a mismatch.)</p>
<p><b>-p</b></p>
<p>Causes the alignment to be displayed on stderr.</p>
<p><b>-s</b></p>
<p>causes <i>only</i> the score to printed.</p>
<p><b>-m</b> <i>mval</i></p>
<p>is the maximum allowed gap (default is 3).</p>
<p><i>seq1</i> and <i>seq2</i></p>
<p>are the sequences to be aligned.</p>
<p><i>mode</i></p>
<p>is one of <i>g</i>, <i>G</i>, <i>l</i>, or <i>L</i> specifying a global, global end-anchored, local, or local end-anchored alignment respectively. For backward compatibility <i>e</i> is equivalent to <i>G</i>.</p> <h2>REFERENCE</h2>
<p>Please cite Rozen, S., Skaletsky, H. &quot;Primer3 on the WWW for general users and for biologist programmers.&quot; In S. Krawetz and S. Misener, eds. Bioinformatics Methods and Protocols in the series Methods in Molecular Biology. Humana Press, Totowa, NJ, 2000, pages 365-386.</p> <h2>SEE ALSO</h2>
<p><b>primer3_core</b>(1) <b>oligotm</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996,1997,1998,1999,2000,2001,2004,2006,2007,2008 Whitehead Institute for Biomedical Research, Steve Rozen (http://jura.wi.mit.edu/rozen), Helen Skaletsky <br/>
</p>
<p>All rights reserved. On Debian-based systems, please consult /usr/share/doc/primer3/copyright to read the licence of ntdpal.</p>
<p>This manual page was written by Charles Plessy &lt;plessy@debian.org&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the same terms as oligotm itself.</p>
