---
title: "Xray::Absorption::Shaltout(3)"
name: "xray-absorption-shaltout"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xray-absorption-shaltout/"
description: "Xray::Absorption::Shaltout – Perl interface to the Shaltout tables"
---

<dl> 
<dt>&quot;cross_section&quot;</dt> 
<dd>Example:  <pre>   $xsec = Xray::Absorption -&gt; cross_section($elem, $energy, $mode);
   @xsec = Xray::Absorption -&gt; cross_section($elem, \@energy, $mode);
    </pre> <p>The $mode argument is different here than for the other resources. The options are &quot;xsec&quot;, &quot;photo&quot;, &quot;coherent&quot; and &quot;incoherent&quot;, telling this method to return the full cross-section or just the photoelectric, coherent, or incoherent portions.</p> <p>The values for all cross-sections are computed as log-log polynomials as described in the original paper by Shaltout et al.</p> </dd>
</dl> <h2>NAME</h2>
<p>Xray::Absorption::Shaltout - Perl interface to the Shaltout tables</p> <h2>SYNOPSIS</h2>
<pre><code>   use Xray::Absorption;
   Xray::Absorption -&gt; load("shaltout");</code></pre><p>See the documentation for Xray::Absorption for details.</p><h2>DESCRIPTION</h2>
<p>This module is inherited by the Xray::Absorption module and provides access to the data contained in</p>

<pre>  Update of photoelectric absorption coefficients in the tables of McMaster
  Abdallah Shaltout, Horst Ebel, and Robert Svagera
  X-Ray Spectrometry (2006) vol. 35, p. 52-56
</pre>
<p>The data is contained in a database file called <i>shaltout.db</i> which is generated at install time from a flat text database of the data which can be found at &lt;http://www.ifp.tuwien.ac.at/forschung/abdallah.shaltout/&gt; as explained in the reference.</p>
<p>The required Chemistry::Elements module is available from CPAN in the miscellaneous modules section.</p> <h2>EDGE AND LINE ENERGIES</h2>
<p>The Shaltout data resource includes all K, L, M, and N edges but does not provide any of the line energies. An minimal set of line energies is imported from the McMaster data resource.</p> <h2>BUGS AND THINGS TO DO</h2>
<p>This module has not be tested sufficiently.</p> <h2>AUTHOR</h2>
<pre>  Bruce Ravel, bravel@bnl.gov
  http://cars9.uchicago.edu/~ravel/software/Absorption/
</pre>
