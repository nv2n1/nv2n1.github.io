---
title: "plpsty(3)"
name: "plpsty"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plpsty/"
description: "plpsty – Select area fill pattern"
---

<p><b>plpsty</b> - Select area fill pattern</p> <h2>SYNOPSIS</h2>
<pre><code>plpsty(patt)</code></pre><h2>DESCRIPTION</h2>
<p>If <i>patt</i> is zero or less use either a hardware solid fill if the drivers have that capability (virtually all do) or fall back to a software emulation of a solid fill using the eighth area line fill pattern. If 0 &lt; <i>patt</i> &lt;= 8, then select one of eight predefined area line fill patterns to use (see <b>plpat</b>(3plplot) if you desire other patterns).</p>
<p>Redacted form: <b>plpsty(patt)</b></p>
<p>This function is used in examples 12, 13, 15, 16, and 25.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>patt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The desired pattern index. If <i>patt</i> is zero or less, then a solid fill is (normally, see qualifiers above) used. For <i>patt</i> in the range from 1 to 8 and assuming the driver has not supplied line fill capability itself (most deliberately do not so that line fill patterns look identical for those drivers), the patterns consist of (1) horizontal lines, (2) vertical lines, (3) lines at 45 degrees, (4) lines at -45 degrees, (5) lines at 30 degrees, (6) lines at -30 degrees, (7) both vertical and horizontal lines, and (8) lines at both 45 degrees and -45 degrees.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
