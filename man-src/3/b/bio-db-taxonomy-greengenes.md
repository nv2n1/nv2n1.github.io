---
title: "Bio::DB::Taxonomy::greengenes(3)"
name: "bio-db-taxonomy-greengenes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-taxonomy-greengenes/"
description: "Bio::DB::Taxonomy::greengenes – Use the Greengenes taxonomy"
---

<p>Bio::DB::Taxonomy::greengenes – Use the Greengenes taxonomy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::Taxonomy;
  my $db = Bio::DB::Taxonomy-&gt;new(
     -source   =&gt; 'greengenes',
     -taxofile =&gt; 'taxonomy_16S_candiv_gg_2011_1.txt'
  );</code></pre><h2>DESCRIPTION</h2>
<p><i>This module is in beta. Its interface or its results may change in a future update.</i></p>
<p>Bio::DB::Taxonomy::greengenes is an implementation of Bio::DB::Taxonomy which stores and accesses the Greengenes taxonomy of Bacteria and Archaea. Internally, it keeps the taxonomy into memory by using Bio::DB::Taxonomy::list. As a consequence, note that the IDs assigned to the taxonomy nodes, e.g. gg123, are arbitrary, contrary to the pre-defined IDs that NCBI assigns to taxons.</p>
<p>The latest release of the Greengene taxonomy (2011) contains about 4,600 taxa and occupies about 4MB of memory once parsed into a Bio::DB::Taxonomy::greengenes object. The taxonomy files taxonomy_16S_all_gg_2011_1.txt and taxonomy_16S_candiv_gg_2011_1.txt that this module can use are available from &lt;http://www.secondgenome.com/go/2011-greengenes-taxonomy/&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::DB::Taxonomy::greengenes-&gt;new();
 Function: Builds a new Bio::DB::Taxonomy::greengenes object 
 Returns : an instance of Bio::DB::Taxonomy::greengenes
 Args    : -taxofile  =&gt; name of the file containing the taxonomic information,
                         typically 'taxonomy_16S_candiv_gg_2011_1.txt' (mandatory)
</pre>
