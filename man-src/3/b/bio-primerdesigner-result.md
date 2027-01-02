---
title: "Bio::PrimerDesigner::Result(3)"
name: "bio-primerdesigner-result"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-primerdesigner-result/"
description: "Bio::PrimerDesigner::Result – a class for handling primer design or validation results"
---

<p>Bio::PrimerDesigner::Result – a class for handling primer design or validation results</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::PrimerDesigner;
 
  #  
  # primer3  
  #  
  my $primer3_obj = Bio::PrimerDesigner-&gt;new( program =&gt; 'primer3 );  
  my $result = $primer3_obj-&gt;design( %hash_of_options );
  my $left_primer = $result-&gt;left;  
  my @left_primers = $result-&gt;left(1..$num_primers);  
 
  #
  # e-PCR -- first make a hash of options from primer3 results
  # then run e-PCR
  #
  my $epcr_obj = Bio::PrimerDesigner-&gt;new( program =&gt; 'primer3 );
  my $epcr_result = $epcr_obj-&gt;design( %hash_of_options );
  my $num_products = $epcr_result-&gt;products; 
 
  #
  # one product
  #
  my $first_prod_size = $epcr_result-&gt;size;
  my $first_prod_start = $epcr_result-&gt;start;
  my $first_prod_stop = $epcr_result-&gt;start;  
 
  #
  # more than one product
  #
  my @pcr_product_sizes = ();
  for (1..$num_products) {
      push @pcr_product_sizes, $epcr_result-&gt;size;   
  }</code></pre><h2>DESCRIPTION</h2>
<pre> Bio::PrimerDesigner::Result will autogenerate result access methods
 for for Native Boulder IO keys and Bio::PrimerDesigner keys for
 primer3, e-PCR, isPcr and ipcress.
</pre> <h2>METHODS</h2> <h3>keys</h3>
<pre> This handles result method calls made via the
 Bio::PrimerDesigner::Result object.  Returns either a scalar or list
 depending on the on the arguments:
  ------------------+------------------------
   Args passed      |  Returns
  ------------------+------------------------
   none                scalar value for set 1
   numeric n           scalar value for set n
   numeric list 1..n   list with n elements
 The aliased output methods (below) return a string when called in a 
 scalar context and a list when called in a list context.  The native 
 primer3 (Boulder IO) keys can also be used.  There are also e-PCR,
 isPcr and ipcress specific methods
</pre>
<p><b>Primer3 keys</b></p>
<ul> <li>left -- left primer sequence</li> <li>right -- right primer sequence</li> <li>hyb_oligo -- internal oligo sequence</li> <li>startleft -- left primer 5' sequence coordinate</li> <li>startright -- right primer 5' sequence coordinate</li> <li>tmleft -- left primer tm</li> <li>tmright -- right primer tm</li> <li>qual -- primer pair penalty (Q value)</li> <li>lqual -- left primer penalty</li> <li>rqual -- right primer penalty</li> <li>leftgc -- left primer % gc</li> <li>rightgc -- right primer % gc</li> <li>lselfany -- left primer self-complementarity (any)</li> <li>lselfend -- left primer self-complementarity (end)</li> <li>rselfany -- right primer self-complementarity (any)</li> <li>rselfend -- right primer self-complementarity (end)</li> <li>pairanycomp -- primer pair complementarity (any)</li> <li>pairendcomp -- primer pair complementarity (end)</li> <li>lendstab -- left primer end stability</li> <li>rendstab -- right primer end stability</li> <li>amplicon -- amplified PCR product</li>
</ul>
<p><b>Other keys</b></p>
<ul> <li>products -- number of PCR products</li> <li>size -- product size</li> <li>start -- product start coordinate</li> <li>stop -- product stop coordinate</li> <li>end -- synonymous with stop</li> <li>strand -- strand of product relative to the ref. sequence (isPCR, ipcress)</li> <li>amplicon -- returns the PCR product (isPCR only)</li>
</ul> <h2>AUTHOR</h2>
<p>Copyright (c) 2003-2009 Sheldon McKay &lt;mckays@cshl.edu&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>Bio::PrimerDesigner.</p>
