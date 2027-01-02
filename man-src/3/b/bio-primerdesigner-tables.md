---
title: "Bio::PrimerDesigner::Tables(3)"
name: "bio-primerdesigner-tables"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-primerdesigner-tables/"
description: "Bio::PrimerDesigner::Table – Draw HTML tables for PCR primer display"
---

<p>Bio::PrimerDesigner::Table -- Draw HTML tables for PCR primer display</p> <h2>DESCRIPTION</h2>
<p>Draws simple HTML tables to display Bio::PrimerDesigner PCR primer design and e-PCR results for web applications.</p> <h2>METHODS</h2> <h3>info_table</h3>
<p>Prints a two-column table for generic, key-value style annotations. Expects to be passed the name of the gene/feature/etc. and a hash of attributes. If there is an 'image' key, the value is assumed to be an image URL, which is printed in a double-wide cell at the bottom of the table.</p>

<pre>  my $gene       = 'Abc-1';
  my %gene_info  = (
      Chromosome =&gt; I,
      Start      =&gt; 100450,
      Stop       =&gt; 102893,
      Strand     =&gt; '+'
  );
  my $page = Bio::PrimerDesigner::Tables-&gt;new;
  $page-&gt;info_table( $gene, %gene_info );
</pre> <h3>PCR_header</h3>
<p>Returns a generic header for the PCR primer table. Does not expect any argumments.</p> <h3>PCR_set</h3>
<p>Returns the top row for the PCR primer table. Expects the primer set number as its only argument.</p> <h3>PCR_row</h3>
<p>Returns table rows with PCR primer info. Should be called once for each primer pair. Expects to be passed a hash containing the Bio::PrimerDesigner::Result object and the primer set number and an (optional) label.</p>

<pre>  my $pcr_row =  PCR_row( 
      primers =&gt; $result_obj,
      setnum  =&gt; $set_number,
      label   =&gt; $label
  );
</pre> <h3>ePCR_row</h3>
<p>Returns table rows summarizing e-PCR results. Expects to be passed an Bio::PrimerDesigner::Result e-PCR results object and an optional e-PCR label.</p> <h3>render</h3>
<p>Renders the image URL. Expects to be passed a hash of the map start and stop, and other features to be mapped (i.e. gene,forward_primer,reverse_primer, label,start and stop of each feature, and gene strand).</p>

<pre>  my $image =  $page-&gt;render( 
      start =&gt; $startleft,
      stop  =&gt; $startright,
      feat  =&gt; $features
  );
</pre> <h3>PCR_map</h3>
<p>Returns a 6 column wide table cell with the &lt;IMG ...&gt; info. Will display the image of mapped primers in the browser when passed the image URL.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2009 Sheldon McKay &lt;mckays@cshl.edu&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>Bio::PrimerDesigner::primer3, Bio::PrimerDesigner::epcr.</p>
