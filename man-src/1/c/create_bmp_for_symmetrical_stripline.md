---
title: "create_bmp_for_symmetrical_stripline(1)"
name: "create_bmp_for_symmetrical_stripline"
section: "1"
letter: "c"
url: "/docs/linux/man/1-create_bmp_for_symmetrical_stripline/"
description: "create_bmp_for_symmetrical_stripline – bitmap generator for thin conductor between two infinite groundplanes (part of atlc)"
---

<p><b>create_bmp_for_symmetrical_stripline</b> - bitmap generator for thin conductor between two infinite groundplanes (part of <b>atlc</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>create_bmp_for_symmetrical_stripline [-v] W H w bitmapfile</code></pre><h2>WARNING</h2>
<p>This man page is not a complete set of documentation - the complexity of the atlc project makes man pages not an ideal way to document it, although out of completeness, man pages are produced. The best documentation that was current at the time the version was produced should be found on your hard drive, usually at <br/> /usr/local/share/atlc/docs/html-docs/index.html <br/> although it might be elsewhere if your system administrator chose to install the package elsewhere. Sometimes, errors are corrected in the documentation and placed at http://atlc.sourceforge.net/ before a new release of atlc is released. Please, if you notice a problem with the documentation - even spelling errors and typos, please let me know.</p>
 <h2>DESCRIPTION</h2>
<p><b>create_bmp_for_symmetrical_stripline</b> is a pre-processor for <b>atlc</b>, the finite difference program that is used to calculate the properties of a two-conductor electrical transmission line of arbitrary cross section. The program <b>create_bmp_for_symmetrical_stripline</b> is used as a fast way of generating bitmaps (there is no need to use a graphics program), for a 1 pixel thick conductor of width w, centrally located inside a pair of groundplanes of width W and separation H. This has an exact analytical answer, when the inner is infinitely thin and the width W is infinitely wide. This theoretical impedance is also calculated by the create_bmp_for_symmetrical_stripline. It is therefore used as a test of atlc.</p>
<p>----------------------------------------------------- ^ <br/> | | | <br/> | | | <br/> | &lt;----------w-----------&gt; | | <br/> | | H <br/> | | | <br/> | | | <br/> ----------------------------------------------------- v <br/> &lt;-------------------------W-------------------------&gt;</p>
<p>The parameters 'W' and 'H' and the inner dimensions of the outer conductor. The outer dimensions of the inner conductor are 'w' and 'c'. The inner conductor is assumed to rest on a dielectric (Er2) which is 'd' wide and outer conductor an the inner conductor is offset 'b' from the left hand sidewall of the outer conductor. The whole region is surrounded by a dielectric of relative permittivity 'Er1'. The dielectrics 'Er1' and then 'Er1' and 'Er2' will both be 1.0</p>
<p>The bitmaps produced by <b>create_bmp_for_symmetrical_stripline</b> are 24-bit bit colour bitmaps, as are required by <b>atlc</b>. Currently create_bmp_for_symmetrical_stripline only produces bitmaps with white (vacuum) dielectrics.</p>
 <h2>OPTIONS</h2>
<p><b>-v</b> <br/> Print the theoeretical impedance Zo. This only works if the width W is sufficiently wide, otherwise atlc and the value printed here would disagree wildly.</p>
 <h2>SEE ALSO</h2>
<p>atlc(1) create_bmp_for_circ_in_circ(1) create_bmp_for_circ_in_rect(1) create_bmp_for_microstrip_coupler(1) create_bmp_for_rect_cen_in_rect(1) create_bmp_for_rect_cen_in_rect_coupler(1) create_bmp_for_rect_in_circ(1) create_bmp_for_rect_in_rect(1) create_bmp_for_stripline_coupler(1) design_coupler(1) find_optimal_dimensions_for_microstrip_coupler(1) readbin(1)</p>
<p>http://atlc.sourceforge.net - Home page <br/> http://sourceforge.net/projects/atlc - Download area <br/> atlc-X.Y.Z/docs/html-docs/index.html - HTML docs <br/> atlc-X.Y.Z/docs/qex-december-1996/atlc.pdf - theory paper <br/> atlc-X.Y.Z/examples - examples <br/>
</p>
