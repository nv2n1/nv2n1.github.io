---
title: "Bio::DB::Taxonomy::silva(3)"
name: "bio-db-taxonomy-silva"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-taxonomy-silva/"
description: "Bio::DB::Taxonomy::silva – Use the Silva taxonomy"
---

<p>Bio::DB::Taxonomy::silva – Use the Silva taxonomy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::Taxonomy;
  my $db = Bio::DB::Taxonomy-&gt;new(
     -source   =&gt; 'silva',
     -taxofile =&gt; 'SSURef_108_tax_silva_trunc.fasta',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of Bio::DB::Taxonomy which stores and accesses the Silva taxonomy. Internally, Bio::DB::Taxonomy::silva keeps the taxonomy into memory by using Bio::DB::Taxonomy::list. As a consequence, note that the IDs assigned to the taxonomy nodes, e.g. sv72, are arbitrary, contrary to the pre-defined IDs that NCBI assigns to taxons. Note also that no rank names or common names are assigned to the taxa of Bio::DB::Taxonomy::silva.</p>
<p>The latest Silva taxonomy (2011) contains about 126,000 taxa and occupies about 124 MB of memory once parsed into a Bio::DB::Taxonomy::silva object. Obviously, it can take a little while to load.</p>
<p>The taxonomy file SSURef_108_tax_silva_trunc.fasta that this module uses is available from &lt;http://www.arb-silva.de/no_cache/download/archive/release_108/Exports/&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Florent Angly</h2>
<p>florent.angly@gmail.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::DB::Taxonomy::silva-&gt;new();
 Function: Builds a new Bio::DB::Taxonomy::silva object 
 Returns : an instance of Bio::DB::Taxonomy::silva
 Args    : -taxofile  =&gt; name of the FASTA file containing the taxonomic information,
                         typically 'SSURef_108_tax_silva_trunc.fasta' (mandatory)
</pre>
