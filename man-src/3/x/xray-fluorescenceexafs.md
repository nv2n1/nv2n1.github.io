---
title: "Xray::FluorescenceEXAFS(3)"
name: "xray-fluorescenceexafs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-fluorescenceexafs/"
description: "Ifeffit::Demeter::FluorescenceEXAFS – Corrections for fluorescence EXAFS data"
---

<p>Ifeffit::Demeter::FluorescenceEXAFS – Corrections for fluorescence EXAFS data</p> <h2>DESCRIPTION</h2>
<p>This provides class methods for computing corrections to fluorescence EXAFS data due to normalization, I0, and self-absorption effects. The corrections are computed from x-ray absorption coefficients provided by the Xray::Absorption package.</p> <h2>METHODS</h2>
<p>Note that the values returned for all methods depend on the data resource used. See Xray::Absorption.</p>
<dl> 
<dt>&quot;mcmaster&quot;</dt> 
<dd>This is called &quot;mcmaster&quot; for historical reasons. It calculates the normalization correcion for a given element.  <pre>  $sigma_mm = Xray::FluorescenceEXAFS-&gt;mcmaster($element, $edge);
    </pre> <p>It takes the central atoms tag and the alphanumeric edge symbol as arguments and returns the normalization correction in units of Angstrom squared.</p> <p>&quot;normalization&quot; and &quot;edgestep&quot; are aliases for this method.</p> </dd> 
<dt>&quot;i0&quot;</dt> 
<dd>This calculates the correcion due to the I0 fill gases in a fluorescence experiment.  <pre>  $gases = {nitrogen=&gt;$nitrogen, argon=&gt;$argon, krypton=&gt;$krypton};
  $sigma_i0 = Xray::FluorescenceEXAFS-&gt;i_zero($central, $edge, $gases);
    </pre> <p>It takes the central atoms tag, the alphanumeric edge symbol, and a reference to a hash containing the volume percentages of the three gases as arguments. It assumes that any remaining volume is filled with helium and it correctly accounts for the fact that nitrogen is a diatom. It returns the I0 correction in units of Angstrom squared.</p> <p>&quot;i_zero&quot; and &quot;izero&quot; are aliases for this method.</p> </dd> 
<dt>&quot;self&quot;</dt> 
<dd>This calculates the correcion due to self-absorption fluorescence experiment. It assumes that the sample is infinately thick and that the entry and exit angles of the photons are the same.  <pre>  $contents = {Y=&gt;1, Ba=&gt;2, Cu=&gt;3, O=&gt;7};
  ($amp_i0, $sigma_i0) = Xray::FluorescenceEXAFS-&gt;self($central, $edge, $contents);
    </pre> <p>It takes the central atoms tag, the alphanumeric edge symbol, and a reference to a hash which counts the atoms in the unit cell. It returns a list whose zeroth element is the multiplicative amplitude correction and whose first element is the sigma^2 correction in units of Angstrom squared.</p> <p>&quot;overabsorption&quot; is an aliases for this method.</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Fourth cumulant corrections are not calculated.</li> <li>Geometry and thickness effects are not included in the self absorption calculation</li>
</ul>
<p>Please report problems to Bruce Ravel (bravel AT bnl DOT gov)</p>
<p>Patches are welcome.</p> <h2>AUTHOR</h2>
<p>Bruce Ravel (bravel AT bnl DOT gov)</p>
<p>http://cars9.uchicago.edu/~ravel/software/</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2008 Bruce Ravel (bravel AT bnl DOT gov). All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
