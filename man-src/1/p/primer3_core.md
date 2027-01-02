---
title: "primer3_core(1)"
name: "primer3_core"
section: "1"
letter: "p"
url: "/docs/linux/man/1-primer3_core/"
description: "primer3_core – Designs primers for PCR"
---

<p>primer3_core – Designs primers for PCR</p> <h2>SYNOPSIS</h2>
<pre><code>primer3_core [-format_output] [-strict_tags] [&lt; input_file]</code></pre><h2>DESCRIPTION</h2>
<p>primer3_core picks primers for PCR reactions, considering as criteria oligonucleotide melting temperature, size, GC content and primer-dimer possibilities, PCR product size, positional constraints within the source sequence, and miscellaneous other constraints.</p>
<p>By default, primer3_core accepts input and produces output in Boulder-io format, a pre-XML text-based input/output format for program-to-program data interchange format. The Boulder-io format and the commands that primer3_core understands are described in the <i>README</i> file, which on Debian systems can be found in <i>/usr/share/doc/primer3/</i>.</p> <h2>OPTIONS</h2>
<p><b>-format_output</b></p>
<p>Prints a more user-oriented report for each sequence.</p>
<p><b>-strict_tags</b></p>
<p>primer3_core echoes and ignores any tags it does not recognize, unless the <b>-strict_tags</b> flag is set on the command line, in which case primer3_core prints an error in the PRIMER_ERROR output tag, and prints additional information on stdout; this option can be useful for debugging systems that incorporate primer.</p>
<p>Note</p>
<p>The old flag -2x_compat is no longer supported.</p> <h2>EXIT STATUS CODES</h2>
<p>•0 on normal operation.</p>

<p>•-1 under the following conditions: illegal command-line arguments, unable to fflush stdout, unable to open (for writing and creating) a .for, .rev or .int file (probably due to a protection problem).</p>

<p>•-2 on out-of-memory.</p>

<p>•-3 empty input.</p>

<p>•-4 error in a &quot;Global&quot; input tag (message in PRIMER_ERROR).</p> <h2>REFERENCE</h2>
<p>Please cite Rozen, S., Skaletsky, H. &quot;Primer3 on the WWW for general users and for biologist programmers.&quot; In S. Krawetz and S. Misener, eds. Bioinformatics Methods and Protocols in the series Methods in Molecular Biology. Humana Press, Totowa, NJ, 2000, pages 365-386.</p> <h2>SEE ALSO</h2>
<p><b>ntdpal</b>(1) <b>oligotm</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996,1997,1998,1999,2000,2001,2004,2006,2007,2008 Whitehead Institute for Biomedical Research, Steve Rozen (http://jura.wi.mit.edu/rozen), Helen Skaletsky <br/>
</p>
<p>All rights reserved. On Debian-based systems, please consult <i>/usr/share/doc/primer3/copyright</i> to read the licence of primer3_core.</p>
<p>This manual page was written by Steffen Moeller &lt;moeller@debian.org&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the same terms as primer3_core itself.</p>
