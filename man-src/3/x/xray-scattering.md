---
title: "Xray::Scattering(3)"
name: "xray-scattering"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-scattering/"
description: "Xray::Scattering – X-ray scattering data for the elements"
---

<p>Xray::Scattering – X-ray scattering data for the elements</p> <h2>SYNOPSIS</h2>
<pre><code>  use Xray::Scattering;
  Xray::Scattering-&gt;load('CroMann');
  $fnot = Xray::Scattering-&gt;get_f($symb, $d);
  Xray::Scattering-&gt;load('WaasKirt');
  $fnot = Xray::Scattering-&gt;get_f($symb, $d);</code></pre><h2>DESCRIPTION</h2>
<p>This module supports access to X-ray scattering data for atoms and ions. It is designed to be a transparent interface to scattering data from a variety of sources. Currently, the only sources of data are the Cromer-Mann tables from the International Tables of Crystallography and the 1995 Waasmaier-Kirfel tables. More resources can be added easily.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;available&quot;</dt> 
<dd>This method returns a list of data resources available to this module. Currently this returns an array consisting of these strings:  <pre>  Cromer-Mann  Waasmaier-Kirfel  None
    </pre> <p>The first two are functional interfaces to those databases. The third is a fallback subclass which returns default values for all methods.</p> </dd> 
<dt>&quot;get_valence&quot;</dt> 
<dd>This returns the element/valence symbol in the proper form for use with other methods. $elem is a two-letter atomic symbol, and $valence is the valence of the ion. $valence can be an integer, a float, a dot or the string &quot;va&quot;.  <pre>   $symbol = Xray::Scattering-&gt;get_valence($elem, $valence)
    </pre> <p>Unless the valence is a dot or the string &quot;va&quot;, the nearest integer to $valence is used with the element symbol to construct the element/valence symbol. As an example, &quot;$symbol eq &quot;Cu2+&quot;&quot; if &quot;$elem eq &quot;Cu&quot;&quot; and &quot;$valence == 2&quot;.</p> </dd>
</dl> <h2>SUBCLASS METHODS</h2>
<p>All the available subclasses corresponding to the data resources provide their own versions of the following methods:</p>
<dl> 
<dt>&quot;get_f&quot;</dt> 
<dd>This function calculates the Thomson scattering for a given symbol and d-spacing. The Thomson scattering depends only on the momentum transfer. The d-spacing of the scattering planes is a closely related quantity and is easily calculated from the crystal structure, see Xtal.pm.  <pre>  $symb = &quot;Ce3+&quot;;
  $fnot = Xray::Scattering-&gt;get_f($symb, $d);
    </pre> <p>If the symbol cannot be found in the table, &quot;get_f&quot; returns 0. It also returns 0 when $symbol consists of whitespace or is &quot;null&quot; or &quot;nu&quot;. If $symbol is a number or the name of an element, then it assumes you want the Thomson scattering for the neutral element. The absolute value of $d_spacing is used by this function.</p> <p>The &quot;None&quot; subclass always returns 0.</p> <p>If you ask for a valence state that is not in the table but for an element whose 0+ state is in the table, this method returns the scattering factor for the 0 valent atom.</p> </dd> 
<dt>&quot;get_coefficients&quot;</dt> 
<dd>This returns the 9 (Cromer-Mann) or 11 (Waasmaier-Kirfel) element list containing the coefficients for the given symbol.  <pre>   @coefs = Xray::Scattering-&gt;get_coefficients($symb)
    </pre> <p>See the documents for the subclasses for the order of the coefficients. The None subclass always returns a list of 11 zeros.</p> <p>If you ask for a valence state that is not in the table but for an element whose 0+ state is in the table, this method returns the coefficients for the 0 valent atom.</p> </dd> 
<dt>&quot;has&quot;</dt> 
<dd>This is a test of whether a given symbol is tabulated in the selected data resource table. It returns the symbol itself if found in the table or 0 if it is not in the table.  <pre>  $symb = &quot;Ce3+&quot;;
  $has = Xray::Scattering-&gt;has($symb);
    </pre> <p>The None subclass returns the symbol itself.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Ravel, bravel AT bnl DOT gov</p>
<p>http://cars9.uchicago.edu/~ravel/software/exafs/</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2008 Bruce Ravel (bravel AT bnl DOT gov). All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
