---
title: "Xray::Absorption::McMaster(3)"
name: "xray-absorption-mcmaster"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-absorption-mcmaster/"
description: "Xray::Absorption::McMaster – Perl interface to the McMaster tables"
---

<dl> 
<dt>&quot;cross_section&quot;</dt> 
<dd>Example:  <pre>   $xsec = Xray::Absorption -&gt; cross_section($elem, $energy, $mode);
   @xsec = Xray::Absorption -&gt; cross_section($elem, \@energy, $mode);
    </pre> <p>The $mode argument is different here than for the other resources. The options are &quot;xsec&quot;, &quot;photo&quot;, &quot;coherent&quot; and &quot;incoherent&quot;, telling this method to return the full cross-section or just the photoelectric, coherent, or incoherent portions.</p> <p>The values for all cross-sections are computed as log-log polynomials as described in the original paper by McMaster et al.</p> </dd>
</dl> <h2>NAME</h2>
<p>Xray::Absorption::McMaster - Perl interface to the McMaster tables</p> <h2>SYNOPSIS</h2>
<pre><code>   use Xray::Absorption;
   Xray::Absorption -&gt; load("mcmaster");</code></pre><p>See the documentation for Xray::Absorption for details.</p><h2>DESCRIPTION</h2>
<p>This module is inherited by the Xray::Absorption module and provides access to the data contained in the 1969 McMaster tables.</p>
<p>The data in this module, commonly referred to as &quot;The McMaster Tables&quot;, was originally published as</p>

<pre>  Compilation of X-Ray Cross Sections
  W.H. McMster, N. Kerr Del Grande, J.H. Mallett, J.H. Hubbell
  National Bureau of Standards
  UCRL-50174 Section II Revision 1
  (1969)
  Available from National Technical Information Services L-3
  United States Department of Commerce
</pre>
<p>This can be a bit difficult to find. IIT's Galvin library has kindly made a scan of it available: http://www.gl.iit.edu/govdocs/resources/xray.html</p>
<p>The data is contained in a database file called <i>mcmaster.db</i> which is generated at install time from a flat text database of the McMster data. The data originally comes from <i>mucal.f</i>, a Fortran subroutine originally written by Dr. Pathikrit Bandhyapodhyay.</p>
<p>The required Chemistry::Elements module is available from CPAN in the miscellaneous modules section.</p> <h2>EDGE AND LINE ENERGIES</h2>
<p>The McMaster data resource only includes K and L 1-3 edges. For light elements, it provides only a single L edge energy -- that for the L1 edge. For heavier elements it provides a single M energy, the energy of the M1 edge. It only supplies four generic fluorescence line energies, Kalpha, Kbeta, Lalpha, and Lbeta. In each case the energy provided is the energy of the brightest line of that sort.</p> <h2>BUGS AND THINGS TO DO</h2>
<ul> <li>Make sure this handles fluorescence lines which are in other resources, but not in this resource in a sensible manner.</li> <li>What happens if you call &quot;line_toggle&quot; when this is loaded? How about when elam was loaded but then you switch to this one?</li>
</ul> <h2>AUTHOR</h2>
<pre>  Bruce Ravel, bruce@phys.washington.edu
  http://feff.phys.washington.edu/~ravel/software/Absorption/
</pre>
