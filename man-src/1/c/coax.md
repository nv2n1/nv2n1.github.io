---
title: "coax(1)"
name: "coax"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coax/"
description: "coax – determine impedance of a coaxial structure, where the inner may be offset from the centre if necessary."
---

<p><b>coax</b> - determine impedance of a coaxial structure, where the inner may be offset from the centre if necessary.</p> <h2>SYNOPSIS</h2>
<pre><code>coax [-O offset] d D Er</code></pre><h2>DESCRIPTION</h2>
<p>coax computes the impedance of a coaxial cable, given the outside diameter of the inner conductor d, the internal diameter of the outer conductor D and the relative permittivity of the dielectric Er. If there is an offset between the inner and outer (i.e. the coax is eccentric), the offset can be given as a option. coax uses the equation <br/> Zo=59.95849160 ln(x+sqrt(x^2-1)) /sqrt(Er) Ohms <br/> where x=(d^2+D^2-4 O^2)/(2*D*d)</p> <h2>FILES</h2>
<p>coax does not read/write any files.</p> <h2>SEE ALSO</h2>
<p>atlc(1) <br/> create_bmp_for_circ_in_circ(1) <br/> create_bmp_for_circ_in_rect(1) <br/> create_bmp_for_microstrip_coupler(1) <br/> create_bmp_for_rect_cen_in_rect(1) <br/> create_bmp_for_rect_cen_in_rect_coupler(1) <br/> create_bmp_for_rect_in_circ(1) <br/> create_bmp_for_rect_in_rect(1) <br/> create_bmp_for_stripline_coupler(1) <br/> create_bmp_for_symmetrical_stripline(1) <br/> design_coupler(1) <br/> dualcoax(1) <br/> find_optimal_dimensions_for_microstrip_coupler(1) <br/> readbin(1)</p>
<p>http://atlc.sourceforge.net - Home page <br/> http://sourceforge.net/projects/atlc - Download area <br/> /usr/local/share/atlc/docs/html-docs/index.html - HTML docs <br/> /usr/local/share/atlc/docs/qex-december-1996/atlc.pdf - theory paper <br/> /usr/local/share/atlc/examples - examples <br/>
</p>
