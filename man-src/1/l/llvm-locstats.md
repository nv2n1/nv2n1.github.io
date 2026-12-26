---
title: "llvm-locstats(1)"
name: "llvm-locstats"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-locstats/"
description: "llvm-locstats – calculate statistics on DWARF debug location"
---

<p>llvm-locstats – calculate statistics on DWARF debug location</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-locstats [options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-locstats</b> works like a wrapper around <b>llvm-dwarfdump</b>. It parses <b>llvm-dwarfdump</b> statistics regarding debug location by pretty printing it in a more human-readable way.</p>
<p>The line 0% shows the number and the percentage of DIEs with no location information, but the line 100% shows the information for DIEs where there is location information in all code section bytes (where the variable or parameter is in the scope). The line [50%,60%) shows the number and the percentage of DIEs where the location information is between 50 and 60 percentage of its scope covered.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--only-variables</b></dt> 
<dd>calculate the location statistics only for local variables</dd>
</dl><dl> 
<dt><b>--only-formal-parameters</b></dt> 
<dd>calculate the location statistics only for formal parameters</dd>
</dl><dl> 
<dt><b>--ignore-debug-entry-values</b></dt> 
<dd>ignore the location statistics on locations containing the debug entry values DWARF operation</dd>
</dl><dl> 
<dt><b>--draw-plot</b></dt> 
<dd>make histogram of location buckets generated (requires matplotlib)</dd>
</dl><dl> 
<dt><b>--compare</b></dt> 
<dd>compare the debug location coverage on two files provided, and draw a plot showing the difference (requires matplotlib)</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-locstats</b> returns 0 if the input file were parsed successfully. Otherwise, it returns 1.</p> <h2>EXAMPLE 1</h2>
<p>Pretty print the location coverage on the standard output.</p> 
<pre>llvm-locstats a.out
  =================================================
            Debug Location Statistics
  =================================================
        cov%          samples       percentage(~)
  -------------------------------------------------
     0%                    1              16%
     (0%,10%)              0               0%
     [10%,20%)             0               0%
     [20%,30%)             0               0%
     [30%,40%)             0               0%
     [40%,50%)             0               0%
     [50%,60%)             1              16%
     [60%,70%)             0               0%
     [70%,80%)             0               0%
     [80%,90%)             1              16%
     [90%,100%)            0               0%
     100%                  3              50%
  =================================================
  -the number of debug variables processed: 6
  -PC ranges covered: 81%
  -------------------------------------------------
  -total availability: 83%
  =================================================
</pre>
<h2>EXAMPLE 2</h2>
<p>Generate a plot as an image file.</p> 
<pre>llvm-locstats --draw-plot file1.out
</pre>
<p><br/>
[image]</p><h2>EXAMPLE 3</h2>
<p>Generate a plot as an image file showing the difference in the debug location coverage.</p> 
<pre>llvm-locstats --compare file1.out file1.withentryvals.out
</pre>
<p><br/>
[image]</p><h2>SEE ALSO</h2>
<p><b>llvm-dwarfdump(1) &lt;llvm-dwarfdump.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
