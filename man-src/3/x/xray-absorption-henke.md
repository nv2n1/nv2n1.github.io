---
title: "Xray::Absorption::Henke(3)"
name: "xray-absorption-henke"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-absorption-henke/"
description: "Xray::Absorption::Henke – Perl interface to the Henke tables"
---

<p>Xray::Absorption::Henke – Perl interface to the Henke tables</p> <h2>SYNOPSIS</h2>
<pre><code>   use Xray::Absorption;
   Xray::Absorption -&gt; load("henke");</code></pre><p>See the documentation for Xray::Absorption for details.</p><h2>DESCRIPTION</h2>
<p>This module is inherited by the Xray::Absorption module and provides access to the data contained in the Henke tables of anomalous scattering factors and line and edge energies.</p>
<p>The data in this module, referred to as &quot;The Henke Tables&quot;, was published as</p>

<pre>  B. L. Henke, E. M. Gullikson, and J. C. Davis,
  Atomic Data and Nuclear Data Tables Vol. 54 No. 2 (July 1993).
</pre>
<p>The Henke data is available on the web at http://www-cxro.lbl.gov/optical_constants/ and more information about the data can be obtained from Eric Gullikson &lt;EMGullikson@lbl.gov&gt;.</p>
<p>The data is contained in a database file called <i>henke.db</i> which is generated at install time from the flat text files of the Henke data. The data is stored in a Storable archive using &quot;network&quot; ordering. This allows speedy disk and memory access along with network and platform portability.</p>
<p>The required &quot;File::Spec&quot;, &quot;Chemistry::Elements&quot;, &quot;Storable&quot;, modules are available from CPAN.</p> <h2>METHODS</h2>
<p>The behaviour of the methods in this module is a bit different from other modules used by &quot;Xray::Absorption&quot;. This section describes methods which behave differently for this data resource.</p>
<dl> 
<dt>&quot;get_energy&quot;</dt> 
<dd>Example:  <pre>   $energy = Xray::Absorption -&gt; get_energy($elem, $edge);
    </pre> <p>This behaves similarly to the &quot;get_energy&quot; method of the other resources. When using the Henke data resource, $edge can be any of K, L1-L3, M1-M5, N1-N7, O1-O7, or P1-P3. Line energies are not supplied with the Henke data set. The line energies from the McMaster tables are used.</p> </dd> 
<dt>&quot;cross_section&quot;</dt> 
<dd>Examples:  <pre>   $xsec = Xray::Absorption -&gt; cross_section($elem, $energy, $mode);
   @xsec = Xray::Absorption -&gt; cross_section($elem, \@energy, $mode);
    </pre> <p>This behaves slightly differently from the similar method for the McMaster and Elam resources. The Henke tables are actually tables of anomalous scattering factors and do not come with coherent and incoherent scattering cross-sections. The photo-electric cross-section is calculated from the imaginary part of the anomalous scattering by the formula</p>  <pre>     mu = 2 * r_e * lambda * conv * f_2
    </pre> <p>where, &quot;r_e&quot; is the classical electron radius, lamdba is the photon wavelength, and conv is a units conversion factor.</p>  <pre>     r_e    = 2.817938 x 10^-15 m
     lambda = 2 pi hbar c / energy
     hbar*c = 1973.27053324 eV*Angstrom
     conv   = Avagadro / atomic weight
            = 6.022045e7 / weight in cgs
    </pre> <p>The $mode argument is different here than for the other resources. The options are &quot;xsec&quot;, &quot;f1&quot;, and &quot;f2&quot;, telling this method to return the cross-section or the real or imaginary anomalous scattering factor, respectively.</p> <p>The values for f1 and f2 are computed by linear interpolation of a semi-log scale. Care is taken to avoid the discontinuities at the edges.</p> <p>Because the Henke tables do not include the coherent and incoherent scattering terms, the value returned by &quot;get_energy&quot; may be a bit smaller using the Henke tables than that from the McMaster tables.</p> </dd>
</dl> <h2>EDGE AND LINE ENERGIES</h2>
<p>The Henke data resource provides a fairly complete set of edge energies. Any edge tabulated on the Gwyn William's Table of Electron Binding Energies for the Elements (that's the one published by NSLS and on the door of just about every hutch at NSLS) is in the Henke data resource. The Henke data comes with the same, limited set of fluorescence energies as McMaster.</p> <h2>BUGS AND THINGS TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>It would be nice to improve the inter-/extrapolation near absorption edges. As it stands, these tables produce really poor DAFS output.</dd>
</dl> <h2>AUTHOR</h2>
<pre>  Bruce Ravel, bruce@phys.washington.edu
  http://feff.phys.washington.edu/~ravel/
</pre>
