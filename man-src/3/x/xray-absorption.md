---
title: "Xray::Absorption(3)"
name: "xray-absorption"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-absorption/"
description: "Xray::Absorption – X-ray absorption data for the elements"
---

<p>Xray::Absorption – X-ray absorption data for the elements</p> <h2>SYNOPSIS</h2>
<pre><code>   use Xray::Absorption;
   Xray::Absorption -&gt; load("mcmaster");
   $xsec = Xray::Absorption-&gt;cross_section('Cu', 9000);</code></pre><p>This example returns the cross section of Copper at 9000 eV using the McMaster tables.</p><h2>DESCRIPTION</h2>
<p>This module supports access to X-ray absorption data. It is designed to be a transparent interface to absorption data from a variety of sources. Currently, the only sources of data are the 1969 McMaster tables, the 1999 Elam tables, the 1993 Henke tables, and the 1995 Chantler tables. The Brennan-Cowen implementation of the Cromer-Liberman tables is available as a drop-on-top addition to this package. More resources can be added easily.</p>
<p>Information used to compute the mass energy-absorption coefficient is taken from the tabulations of Hubbell and Seltzer: http://physics.nist.gov/PhysRefData/XrayMassCoef/cover.html</p>
<p>Because this is an object-oriented approach to X-ray absorption data, you must call subroutines as class methods rather than as subroutines:</p>

<pre>   $xsec = Xray::Absorption-&gt;cross_section('Cu', 9000);
</pre>
<p>is correct, but</p>

<pre>   $xsec = Xray::Absorption::cross_section('Cu', 9000);
</pre>
<p>is incorrect. Using class methods rather than a function oriented approach allows the user of the &quot;Xray::Absorption&quot; module to <i>hot</i> <i>swap</i> absorption data resources. For example</p>

<pre>   foreach $resource (Xray::Absorption-&gt;available) {
     Xray::Absorption-&gt;load($resource);
     print $resource, &quot; : &quot;,
           Xray::Absorption-&gt;cross_section('Cu', 9000), $/;
   };
</pre>
<p>compares the cross section of copper at 9 keV as calculated from the all available data resources.</p>
<p>It is necessary to initialize &quot;Xray::Absorption&quot; to use a particular database by invoking the &quot;load&quot; method. This method establishes and changes inheritance.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;current_resource&quot;</dt> 
<dd>Example:  <pre>   $this = Xray::Absorption -&gt; current_resource;
    </pre> <p>Identifies the currently selected resource.</p> </dd> 
<dt>&quot;in_resource&quot;</dt> 
<dd>Example:  <pre>   $is_there = Xray::Absorption -&gt; in_resource($elem);
    </pre> <p>Returns true if $elem is tabulated in the current resource. $elem can be a two letter symbol, the full name of the element, or a Z number.</p> </dd> 
<dt>&quot;get_energy&quot;</dt> 
<dd>Example:  <pre>   $energy = $energy = Xray::Absorption -&gt; get_energy($elem, $edge);
    </pre> <p>Returns the edge energy for $elem. $edge is one of K, L1, L2, L3, M1, etc. $edge may also be the Siegbahn or IUPAC symbol for a fluorescence line. Some data resources provide more lines than others. Some may provide no lines at all. See the documentation for each resource for which lines are available. When either $elem or $edge is an unrecognized symbol, this method returns 0.</p> </dd> 
<dt>&quot;next_energy&quot;</dt> 
<dd>Example:  <pre>   $next = Xray::Absorption -&gt; next_energy($elem, $edge, @list);
    </pre> <p>Given a list of atomic symbols @list, return a list containing the element symbol, edge symbol, and energy in eV of the next highest edge energy after the $edge edge of $elem. This returns an empty list if the any argument is unrecognizable.</p> </dd> 
<dt>&quot;cross_section&quot;</dt> 
<dd>Examples:  <pre>   $xsec = Xray::Absorption -&gt; cross_section($elem, $en, $mode);
   @xsec = Xray::Absorption -&gt; cross_section($elem, \@en, $mode);
    </pre> <p>In scalar context, return the cross section in barns/atom of $elem at $energy. In list context, return a list of cross-sections given a reference to a list of energies. For some data resources, list context may be significantly faster than repeated calls in scalar context, i.e. this</p>  <pre>   @xsec = Xray::Absorption -&gt; cross_section($elem, \@en, $mode);
   foreach (0 .. $#en) {
     ... do something with energy $xsec[$_] ...
   };
    </pre> <p>will be way faster than</p>  <pre>   foreach (@en) {
     $xsec = Xray::Absorption -&gt; cross_section($elem, $en, $mode);
     ... do something with $xsec ...
   };
    </pre> <p>The optional $mode argument tells this method what kind of data to return. The default for all data resources is to return the cross section, however each resource has several other option. For example, the McMaster tables offer along with the absorption cross section, the coherent scattering, the incoherent scattering, or the sum of the three contributions. The allowed values for $mode depend on the data contained in the absorption resource currently loaded, but the default is always to return the photoelectron cross section, or the full cross section if the coherent and incoherent scattering portions are included in the resource. See the documentation for the individual resource modules. If $mode is not given or is given incorrectly, the full cross section is returned.</p> <p>If an energy is requested which is right on an edge, all data resources assume that you want the cross-section just above the edge. The granularity of the comparison between the requested energy and the edge energy is 1 milivolt, so if you want a cross-section just below an edge, you should request an energy that is more than 1 milivolt less than the value returned by &quot;get_energy&quot;.</p> </dd> 
<dt>&quot;data_available&quot;</dt> 
<dd>Example:  <pre>   $is_there = Xray::Absorption -&gt; data_available($elem, $edge);
    </pre> <p>Returns true if the selected resource contains sufficient data for handling the specified element in the energy range around the specified edge. Returns false otherwise.</p> </dd> 
<dt>&quot;available&quot;</dt> 
<dd>Example:  <pre>   @list = Xray::Absorption -&gt; available;
    </pre> <p>Returns a list of all available data resource.</p> </dd> 
<dt>&quot;scattering&quot;</dt> 
<dd>Example:  <pre>   @list = Xray::Absorption -&gt; scattering;
    </pre> <p>Returns a list of all available data resource which contain anomalous scattering functions.</p> </dd> 
<dt>&quot;verbose&quot;</dt> 
<dd>Example:  <pre>   @list = Xray::Absorption -&gt; verbose($arg);
    </pre> <p>Turn verbose operation on or off. If $arg evaluates to true, then warning messages will be printed to standard error. If $arg evaluates to false, then methods will silently return 0 when they encounter problems.</p> </dd> 
<dt>&quot;get_atomic_weight&quot;</dt> 
<dd>Example:  <pre>   $value = Xray::Absorption -&gt; get_atomic_weight($elem);
    </pre> <p>Return the atomic weight of $elem.</p> </dd> 
<dt>&quot;get_density&quot;</dt> 
<dd>Example:  <pre>   $value = Xray::Absorption -&gt; get_density($elem);
    </pre> <p>Return the specific gravity of the pure material of $elem.</p> </dd> 
<dt>&quot;get_conversion&quot;</dt> 
<dd>Example:  <pre>   $value = Xray::Absorption -&gt; get_conversion($elem);
    </pre> <p>Return the factor for converting between barns/atom and cm squared/gram for $elem.</p> </dd> 
<dt>&quot;get_Siegbahn&quot;</dt> 
<dd>Example:  <pre>   $symbol = Xray::Absorption -&gt; get_Siegbahn($sym);
    </pre> <p>Return the short Siegbahn symbol for an x-ray fluorescence line. Thus &quot;Ka1&quot;, &quot;Kalpha1&quot;, and &quot;K-L3&quot; all return &quot;Ka1&quot;. The case of the input symbol does not matter and the symbol is returned capitalized. White space and underscores will be removed from the input symbol. The symbol &quot;lb2,15&quot; is translated to &quot;lb2&quot;. This returns 0 is $sym is not a recognizable symbol for a line.</p> </dd> 
<dt>&quot;get_Siegbahn_full&quot;</dt> 
<dd>Example:  <pre>   $symbol = Xray::Absorption -&gt; get_Siegbahn_full($sym);
    </pre> <p>Return the full Siegbahn symbol for an x-ray fluorescence line. Thus &quot;Ka1&quot;, &quot;Kalpha1&quot;, and &quot;K-L3&quot; all return &quot;Kalpha1&quot;. The case of the input symbol does not matter and the symbol is returned capitalized. White space and underscores will be removed from the input symbol. This returns 0 is $sym is not a recognizable symbol for a line.</p> </dd> 
<dt>&quot;get_IUPAC&quot;</dt> 
<dd>Example:  <pre>   $symbol = Xray::Absorption -&gt; get_IUPAC($sym);
    </pre> <p>Return the IUPAC symbol for an x-ray fluorescence line. Thus &quot;Ka1&quot;, &quot;Kalpha1&quot;, and &quot;K-L3&quot; all return &quot;K-L3&quot;. The case of the input symbol does not matter and the symbol is returned in all capitals. White space and underscores will be removed from the input symbol. This returns 0 is $sym is not a recognizable symbol for a line.</p> </dd> 
<dt>&quot;get_gamma&quot;</dt> 
<dd>Example:  <pre>   $symbol = Xray::Absorption -&gt; get_gamma($sym, $edge);
    </pre> <p>Return an approximation of the core-hole lifetime for the given atomic symbol and edge. This follows Feff very closely. In fact the data used is swiped from the setgam subroutine in Feff, which is in turn swiped from K. Rahkonen and K. Krause, Atomic Data and Nuclear Data Tables, Vol 14, Number 2, 1974. The values given by this routine are a bit different from those given by Feff since a different interpolation is used. For O and P edges a value of 0.1 is returned, as in Feff. If the arguments are not interpretable, a value of 0 is returned.</p> </dd> 
<dt>&quot;get_one_minus_g&quot;</dt> 
<dd>Example:  <pre>   $symbol = Xray::Absorption -&gt; get_g($sym, $energy);
    </pre> <p>Return an approximation of the factor required to translate tabulated cross-section data to the mass energy-absorption coefficient, as described by Hubbell at http://physics.nist.gov/PhysRefData/XrayMassCoef/cover.html.</p> <p>This term, returned as &quot;1-g&quot; relates the the mass attenuation coefficient, &quot;mu/rho&quot;, to the mass energy-absorption coefficient, &quot;mu_en/rho&quot;, as</p>  <pre>    mu_en/rho = (1-g) * mu_tr/rho
    </pre> <p>where the mass energy-transfer coefficient, &quot;mu_tr&quot;, is the sum of the photoabsorption and incoherent cross-sections. (At the energies at which this module is applicable, other cross-sections such as pair production can be ignored.)</p> <p>So, to use this factor, compute the sum of the photoabsorption and incoherent cross-sections at some energy and multiply by the number this method returns.</p> <p>The importance of this term depends on energy and on element. For nitrogen, for example, this term becomes increasingly important above 10 keV. For argon, it is near unity up to about 30 keV.</p> <p>No great care is taken to interpolate correctly around absorption edges. That should be considered a bug.</p> <p>This method returns 1 whenever it's imput data is confusing. That seems safest.</p> </dd>
</dl> <h2>SYMBOLS FOR FLUORESCENCE LINES</h2>
<p>To specify fluorescence lines, Siegbahn or IUPAC symbols may be used. methods are provided for converting between these notations. The Siegbahn notations can be in the short or full forms. Here is a table of all recognized symbols:</p>

<pre>   Full Siegbahn     Short Siegbahn    IUPAC
  -------------------------------------------------
      Kalpha1            Ka1           K-L3
      Kalpha2            Ka2           K-L2
      Kalpha3            Ka3           K-L1
      Kbeta1             Kb1           K-M3
      Kbeta2             Kb2           K-N2,3
      Kbeta3             Kb3           K-M2
      Kbeta4             Kb4           K-N4,5
      Kbeta5             Kb5           K-M4,5
      Lalpha1            La1           L3-M5
      Lalpha2            La2           L3-M4
      Lbeta1             Lb1           L2-M4
      Lbeta2             Lb2           L3-N4,5
      Lbeta3             Lb3           L1-M3
      Lbeta4             Lb4           L1-M2
      Lbeta5             Lb5           L3-O4,5
      Lbeta6             Lb6           L3-N1
      Lgamma1            Lg1           L2-N4
      Lgamma2            Lg2           L1-N2
      Lgamma3            Lg3           L1-N3
      Lgamma6            Lg6           L2-O4
      Ll                 Ll            L3-M1
      Lnu                Ln            L2-M1
      Malpha             Ma            M5-N6,7
      Mbeta              Mb            M4-N6
      Mgamma             Mg            M3-N5
      Mzeta              Mz            M4,5-N6,7
</pre>
<p>In addition, the symbols &quot;Lb2,15&quot; and &quot;Lbeta2,15&quot; are recognized as synonyms for &quot;Lbeta2&quot;. The methods which interpret these symbols will remove spaces and underscores from the input string. Thus &quot;K_alpha_1&quot; and &quot;K a 1&quot; will both be recognized as &quot;Kalpha1&quot;. Since hyphens are part of the IUPAC notation, &quot;K-alpha-1&quot; will not be recognized as &quot;Kalpha1&quot;. Thus use spaces or underscores if you want to make the Siegbahn notation more legible.</p> <h2>ABSORPTION DATA RESOURCES</h2>
<p>Currently, &quot;Xray::Absorption&quot; has the McMaster, Elam, Henke, and Chantler tables as its data resources. New resources may be added over time. This section offers a few guidelines to anyone interested in supplying more resources. It does not matter how the new resource calculates the cross section. That is hidden behind the object-orientedness of the &quot;Xray::Absorption&quot; module. It is essential that the new resource take the namespace &quot;Xray::Absorption::&quot;<i>Resource</i>, where <i>Resource</i> is a descriptive name, like &quot;McMaster&quot; or &quot;Elam&quot;. It is essential that the new resource supply these methods</p>

<pre>    current_resource
    in_resource
    get_energy
    next_energy
    cross_section
</pre>
<p>and that they use the semantics described above. All other methods decribed in the last section are defined in <i>Absorption.pm</i> and do not need to be redefined in the resource modules.</p>
<p>New resources are welcome to define new methods particular to that data resource in addition to the 5 required methods.</p> <h2>UNITS</h2>
<p>All energies returned by the methods of &quot;Xray::Absorption&quot; are in electron volts. All cross sections are in units of barns per atom. A conversion constant between that unit and cm squared per gram is supplied by the &quot;get_conversion&quot; method. Atomic weights are in atomic units. Densities are given as specific gravity (i.e. dimensionless).</p> <h2>BUGS AND THINGS TO DO</h2>
<ul> <li>Check to be sure things are properly unloaded and overloaded when switching resources.</li> <li>Test for pathelogical cases, such as elements that don't exist, that have Z's in the hundreds, energies that are very low or very high, and so on.</li> <li>It would be nice to implement the list that is used by the &quot;next_energy&quot; method as a doubly linked list. In that way, a &quot;previous_energy&quot; method would be trivial.</li>
</ul> <h2>AUTHOR</h2>
<p>Bruce Ravel &lt;bravel@bnl.gov&gt;</p>
<p>http://cars9.uchicago.edu/~ravel/software/</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 1999-2008 Bruce Ravel (bravel AT bnl DOT gov). All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
