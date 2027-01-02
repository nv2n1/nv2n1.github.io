---
title: "Bio::PrimerDesigner(3)"
name: "bio-primerdesigner"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-primerdesigner/"
description: "Bio::PrimerDesigner – Design PCR Primers using primer3 and epcr"
---

<p>Bio::PrimerDesigner – Design PCR Primers using primer3 and epcr</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::PrimerDesigner;
  my $pd = Bio::PrimerDesigner-&gt;new;
  #
  # Define the DNA sequence, etc.
  #
  my $dna   = "CGTGC...TTCGC";
  my $seqID = "sequence 1";
  #
  # Define design parameters (native primer3 syntax)
  #
  my %params = ( 
      PRIMER_NUM_RETURN   =&gt; 2,
      PRIMER_SEQUENCE_ID  =&gt; $seqID,
      SEQUENCE            =&gt; $dna,
      PRIMER_PRODUCT_SIZE =&gt; '500-600'
  );
  #
  # Or use input aliases
  #
  %param = ( 
      num                 =&gt; 2,
      id                  =&gt; $seqID,
      seq                 =&gt; $dna,
      sizerange           =&gt; '500-600'
  ); 
  #
  # Design primers
  #
  my $results = $pd-&gt;design( %params ) or die $pd-&gt;error;
  #
  # Make sure the design was successful
  #
  if ( !$results-&gt;left ) {
      die "No primers found\n", $results-&gt;raw_data;
  }
  #
  # Get results (single primer set)
  #
  my $left_primer  = $results-&gt;left;
  my $right_primer = $results-&gt;right;
  my $left_tm      = $results-&gt;lefttm;
  #
  # Get results (multiple primer sets)
  #
  my @left_primers  = $results-&gt;left(1..3);
  my @right_primers = $results-&gt;right(1..3);
  my @left_tms      = $results-&gt;lefttm(1..3);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::PrimerDesigner provides a low-level interface to the primer3 and epcr binary executables and supplies methods to return the results. Because primer3 and e-PCR are only available for Unix-like operating systems, Bio::PrimerDesigner offers the ability to accessing the primer3 binary via a remote server. Local installations of primer3 or e-PCR on Unix hosts are also supported.</p> <h2>METHODS</h2> <h3>binary_path</h3>
<p>Gets/sets path to the primer3 binary.</p> <h3>design</h3>
<p>Makes the primer design or e-PCR request. Returns an Bio::PrimerDesigner::Result object.</p> <h3>epcr_example</h3>
<p>Run test e-PCR job. Returns an Bio::PrimerDesigner::Results object.</p> <h3>list_aliases</h3>
<p>Lists aliases for primer3 input/output options</p> <h3>list_params</h3>
<p>Lists input options for primer3 or epcr, depending on the context</p> <h3>method</h3>
<p>Gets/sets method of accessing primer3 or epcr binaries.</p> <h3>os_is_unix</h3>
<p>Returns 1 if it looks like the operating system is a Unix variant, otherwise returns 0.</p> <h3>primer3_example</h3>
<p>Runs a sample design job for primers. Returns an Bio::PrimerDesigner::Results object.</p> <h3>program</h3>
<p>Gets/sets which program to use.</p> <h3>run</h3>
<p>Alias to &quot;design.&quot;</p> <h3>url</h3>
<p>Gets/sets the URL for accessing the remote binaries.</p> <h3>verify</h3>
<p>Tests local installations of primer3 or e-PCR to ensure that they are working properly.</p> <h2>AUTHORS</h2>
<p>Copyright (C) 2003-2009 Sheldon McKay &lt;mckays@cshl.edu&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>Bio::PrimerDesigner::primer3, Bio::PrimerDesigner::epcr.</p>
