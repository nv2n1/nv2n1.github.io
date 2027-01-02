---
title: "unknown(1)"
name: "unknown"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unknown/"
description: "unknown – identify possible genotypes for unknowns"
---

<p>unknown – identify possible genotypes for unknowns</p> <h2>SYNOPSIS</h2>
<p>A program to rapidly identify which genotypes are possible for individuals typed as unknowns in the input pedigree.</p><p>unknown [ -cl ]</p><h2>DESCRIPTION</h2>
<p><b>unknown</b> infers possible genotypes and mating combinations for parents with unknown genotypes for <i>ilink</i>(1), <i>mlink</i>(1) and <i>linkmap</i>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Use conditional allele frequencies.</dd> 
<dt><b>-l</b></dt> 
<dd>Choose a good set of loop breakers automatically.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>0	Successful completion</p> <h2>ERRORS</h2>
<pre>10	File not found
255	Failure</pre> <h2>EXAMPLES</h2>
<p>Normally, <b>unknown</b>(1) is run immediately prior to its sister programs, <i>ilink</i>(1), <i>mlink</i>(1) and <i>linkmap</i>(1), like this:</p>
<p>unknown <br/> mlink</p> <h2>FILES</h2>
<p><b>unknown</b>(1) reads the two files <i>pedfile.dat</i> and <i>datafile.dat</i> as its own input and produces various temporary files that are used as input to the next program. These temporary files are <i>ipedfile.dat</i>, <i>upedfile.dat</i>, <i>speedfile.dat</i> and <i>newspeedfile.dat</i>.</p>
 <h2>NOTES</h2>
<p><b>unknown</b>(1) is part of the <b>FASTLINK</b> package, which is a re-implementation of the <b>LINKAGE</b> suite of computer tools that help investigate genetic linkage as first proposed G.M. Lathrop, J.M. Lalouel, C. Julier, and J. Ott.</p> <h2>AUTHORS</h2>
<p>Dylan Cooper, Alejandro Schaffer, and Tony Schurtz based on work originally by Jurg Ott, Ph.D, et. al.</p>
<p>This manual page was written by Elizabeth Barham &lt;lizzy@soggytrousers.net&gt; for the Debian GNU/Linux system (but may be used by others).</p> <h2>WORD-WIDE-WEB</h2>
<p>http://www.ncbi.nlm.nih.gov/CBBResearch/Schaffer/fastlink.html</p> <h2>SEE ALSO</h2>
<p><i>ilink</i>(1), <i>linkmap</i>(1), <i>lodscore</i>(1), <i>mlink</i>(1).</p>
