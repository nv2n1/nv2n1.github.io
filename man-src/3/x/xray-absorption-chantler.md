---
title: "Xray::Absorption::Chantler(3)"
name: "xray-absorption-chantler"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-absorption-chantler/"
description: "Xray::Absorption::Chantler – Perl interface to the Chantler tables"
---

<p>Xray::Absorption::Chantler – Perl interface to the Chantler tables</p> <h2>SYNOPSIS</h2>
<pre><code>   use Xray::Absorption;
   Xray::Absorption -&gt; load("chantler");</code></pre><p>See the documentation for Xray::Absorption for details.</p><h2>DESCRIPTION</h2>
<p>This module is inherited by the Xray::Absorption module and provides access to the data contained in the Chantler tables of anomalous scattering factors and line and edge energies.</p>
<p>The data in this module, referred to as &quot;The Chantler Tables&quot;, was published as</p>

<pre>  C. T. Chantler
  Theoretical Form Factor, Attenuation, and Scattering Tabulation
     for Z = 1 - 92 from E = 1 - 10 eV to E = 0.4 - 1.0 MeV
  J. Phys. Chem. Ref. Data 24, 71 (1995)
</pre>
<p>This can be found on the web at</p>

<pre>  http://physics.nist.gov/PhysRefData/FFast/Text/cover.html
</pre>
<p>The Chantler data is available on the web at</p>

<pre>  http://physics.nist.gov/PhysRefData/FFast/html/form.html
</pre>
<p>More information can be found on the personal web page of C.T. Chantler</p>

<pre>  http://optics.ph.unimelb.edu.au/~chantler/home.html
</pre>
<p>The data contained in a database file called <i>chantler.db</i> which is generated at install time from the flat text files of the Chantler data. The data is stored in a Storable archive using &quot;network&quot; ordering. This allows speedy disk and memory access along with network and platform portability.</p>
<p>The required &quot;File::Spec&quot;, &quot;Chemistry::Elements&quot;, and &quot;Storable&quot; modules are available from CPAN.</p> <h2>METHODS</h2>
<p>The behaviour of the methods in this module is a bit different from other modules used by &quot;Xray::Absorption&quot;. This section describes methods which behave differently for this data resource.</p>
<dl> 
<dt>&quot;get_energy&quot;</dt> 
<dd>Example:  <pre>   $energy = Xray::Absorption -&gt; get_energy($elem, $edge);
    </pre> <p>This behaves similarly to the &quot;get_energy&quot; method of the other resources. When using the Chantler data resource, $edge can be any of K, L1-L3, M1-M5, N1-N7, O1-O5, or P1-P3. Line energies are not supplied with the Chantler data set. The line energies from the McMaster tables are used.</p> </dd> 
<dt>&quot;cross_section&quot;</dt> 
<dd>Example:  <pre>   $xsec = Xray::Absorption -&gt; cross_section($elem, $energy, $mode);
    </pre> <p>This behaves slightly differently from the similar method for the McMaster and Elam resources. The Chantler tables contain anomalous scattering factors and the sum of the coherent and incoherent scattering cross-sections. The photo-electric cross-section is calculated from the imaginary part of the anomalous scattering by the formula</p>  <pre>     mu = 2 * r_e * lambda * conv * f_2
    </pre> <p>where, &quot;r_e&quot; is the classical electron radius, lamdba is the photon wavelength, and conv is a units conversion factor.</p>  <pre>     r_e    = 2.817938 x 10^-15 m
     lambda = 2 pi hbar c / energy
     hbar*c = 1973.27053324 eV*Angstrom
     conv   = Avagadro / atomic weight
            = 6.022045e7 / weight in cgs
    </pre> <p>The $mode argument is different here than for the other resources. The options are &quot;xsec&quot;, &quot;f1&quot;, &quot;f2&quot;, &quot;photo&quot;, and &quot;scatter&quot; telling this method to return the full cross-section cross-section, the real or imaginary anomalous scattering factor, just the photoelectric crosss-section, or just the coherent and incoherent scattering, respectively.</p> <p>The values for f1 and f2 are computed by linear interpolation of a semi-log scale, as described in the literature reference. Care is taken to avoid the discontinuities at the edges.</p> </dd>
</dl> <h2>EDGE AND LINE ENERGIES</h2>
<p>The Chantler data resource provides a fairly complete set of edge energies. Any edge tabulated on the Gwyn William's Table of Electron Binding Energies for the Elements (that's the one published by NSLS and on the door of just about every hutch at NSLS) is in the Chantler data resource. The Chantler data comes with the same, limited set of fluorescence energies as McMaster.</p> <h2>BUGS AND THINGS TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>It would be nice to improve the inter-/extrapolation near absorption edges. As it stands, these tables produce really poor DAFS output.</dd>
</dl> <h2>AUTHOR</h2>
<pre>  Bruce Ravel, bruce@phys.washington.edu
  http://feff.phys.washington.edu/~ravel/software/Absorption
</pre>
