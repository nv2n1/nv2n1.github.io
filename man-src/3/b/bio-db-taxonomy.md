---
title: "Bio::DB::Taxonomy(3)"
name: "bio-db-taxonomy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-taxonomy/"
description: "Bio::DB::Taxonomy – Access to a taxonomy database"
---

<p>Bio::DB::Taxonomy – Access to a taxonomy database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::Taxonomy;
  my $db = Bio::DB::Taxonomy-&gt;new(-source =&gt; 'entrez');
  # use NCBI Entrez over HTTP
  my $taxonid = $db-&gt;get_taxonid('Homo sapiens');
  # get a taxon
  my $taxon = $db-&gt;get_taxon(-taxonid =&gt; $taxonid);</code></pre><h2>DESCRIPTION</h2>
<p>This is a front end module for access to a taxonomy database.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala: bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::DB::Taxonomy-&gt;new(-source =&gt; 'entrez');
 Function: Builds a new Bio::DB::Taxonomy object.
 Returns : an instance of Bio::DB::Taxonomy
 Args    : -source =&gt; which database source 'entrez' (NCBI taxonomy online),
                      'flatfile' (local NCBI taxonomy), 'greengenes' (local
                      GreenGenes taxonomy), 'silva' (local Silva taxonomy), or
                      'list' (Do-It-Yourself taxonomy)
</pre> <h3>get_num_taxa</h3>
<pre> Title   : get_num_taxa
 Usage   : my $num = $db-&gt;get_num_taxa();
 Function: Get the number of taxa stored in the database.
 Returns : A number
 Args    : None
</pre> <h3>get_taxon</h3>
<pre> Title   : get_taxon
 Usage   : my $taxon = $db-&gt;get_taxon(-taxonid =&gt; $taxonid);
 Function: Get a Bio::Taxon object from the database.
 Returns : Bio::Taxon object
 Args    : just a single value which is the database id, OR named args:
           -taxonid =&gt; taxonomy id (to query by taxonid)
             OR
           -name    =&gt; string (to query by a taxonomy name: common name, 
                       scientific name, etc)
</pre> <h3>get_taxonids</h3>
<pre> Title   : get_taxonids
 Usage   : my @taxonids = $db-&gt;get_taxonids('Homo sapiens');
 Function: Searches for a taxonid (typically ncbi_taxon_id) based on a query
           string. Note that multiple taxonids can match to the same supplied
           name.
 Returns : array of integer ids in list context, one of these in scalar context
 Args    : string representing the taxon's name
</pre> <h3>get_tree</h3>
<pre> Title   : get_tree
 Usage   : my $tree = $db-&gt;get_tree(@species_names);
 Function: Generate a tree comprised of the full lineages of all the supplied
           species names. The nodes for the requested species are given
           name('supplied') values corresponding to the supplied name, such that
           they can be identified if the real species name in the database
           (stored under node_name()) is different. The nodes are also given an
           arbitrary branch length of 1.
 Returns : Bio::Tree::Tree
 Args    : A list of species names (strings) to include in the tree.
</pre> <h3>ancestor</h3>
<pre> Title   : ancestor
 Usage   : my $ancestor_taxon = $db-&gt;ancestor($taxon);
 Function: Retrieve the full ancestor taxon of a supplied Taxon from the
           database. 
 Returns : Bio::Taxon
 Args    : Bio::Taxon (that was retrieved from this database)
</pre> <h3>each_Descendent</h3>
<pre> Title   : each_Descendent
 Usage   : my @taxa = $db-&gt;each_Descendent($taxon);
 Function: Get all the descendents of the supplied Taxon (but not their
           descendents, ie. not a recursive fetchall).
 Returns : Array of Bio::Taxon objects
 Args    : Bio::Taxon (that was retrieved from this database)
</pre> <h3>get_all_Descendents</h3>
<pre> Title   : get_all_Descendents
 Usage   : my @taxa = $db-&gt;get_all_Descendents($taxon);
 Function: Like each_Descendent(), but do a recursive fetchall
 Returns : Array of Bio::Taxon objects
 Args    : Bio::Taxon (that was retrieved from this database)
</pre> <h3>_load_tax_module</h3>
<pre> Title   : _load_tax_module
 Usage   : *INTERNAL Bio::DB::Taxonomy stuff*
 Function: Loads up (like use) a module at run time on demand
</pre> <h3>_handle_internal_id</h3>
<pre> Title   : _handle_internal_id
 Usage   : *INTERNAL Bio::DB::Taxonomy stuff*
 Function: Add an internal ID to a taxon object, ensuring that the taxon gets
           the same internal ID, regardless of which database it is retrieved
           from.
 Returns : The assigned internal ID
 Args    : * A Bio::Taxon
           * An optional boolean to decide whether or not to try and do the job
             using scientific name &amp; rank in addition to taxon ID. This is
             useful if your IDs are not comparable to that of other databases,
             e.g. if they are arbitrary, as in the case of Bio::DB::Taxonomy::list.
             CAVEAT: will handle ambiguous names within a database fine, but not
             across multiple databases.
</pre>
