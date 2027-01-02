---
title: "gleSetNumSides(3)"
name: "glesetnumsides"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glesetnumsides/"
description: "gleSetNumSides, gleGetNumSides – Query and Set the cylinder roundness."
---

<p>gleSetNumSides, gleGetNumSides – Query and Set the cylinder roundness.</p> <h2>SYNTAX</h2>
<pre>void gleSetNumSides (int nslices);
int gleGetNumSides (void);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nslices</i></dt> 
<dd>positive integer number of slices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Query and set the GLE cylinder and cone roundness. When GLE draws a cylinder or a cone, it approximates the circular cross-section with a polygon (of 20 sides by default). These subroutines can be used to change the default number of sides in this cross-section. A smaller number of sides can typically be drawn much faster, at the loss of some visual accuracy. Increasing the number of sides to more than 20 will typically have no noticeable visual effect.</p>
 <h2>BUGS</h2>
<p>Multiple threads using GLE share a single global number of sides (although this should be easily fixable because GLE does use a centralized graphics context).</p>
 <h2>SEE ALSO</h2>
<p>glePolyCylinder, glePolyCone</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
