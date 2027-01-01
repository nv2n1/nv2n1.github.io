---
title: "Bio::DB::Taxonomy::flatfile(3)"
name: "bio-db-taxonomy-flatfile"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-taxonomy-flatfile/"
description: "Bio::DB::Taxonomy::flatfile – Use the NCBI taxonomy from local indexed flat files"
---

<p>Bio::DB::Taxonomy::flatfile – Use the NCBI taxonomy from local indexed flat files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::Taxonomy;
  my $db = Bio::DB::Taxonomy-&gt;new(-source    =&gt; 'flatfile' ,
                                  -nodesfile =&gt; 'nodes.dmp',
                                  -namesfile =&gt; 'names.dmp');</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of Bio::DB::Taxonomy which stores and accesses the NCBI taxonomy using flat files stored locally on disk and indexed using the DB_File module RECNO data structure for fast retrieval.</p>
<p>The required database files, nodes.dmp and names.dmp can be obtained from ftp://ftp.ncbi.nih.gov/pub/taxonomy/taxdump.tar.gz</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala: bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::DB::Taxonomy::flatfile-&gt;new();
 Function: Builds a new Bio::DB::Taxonomy::flatfile object 
 Returns : an instance of Bio::DB::Taxonomy::flatfile
 Args    : -directory =&gt; name of directory where index files should be created
           -nodesfile =&gt; name of file containing nodes (nodes.dmp from NCBI)
           -namesfile =&gt; name of the file containing names(names.dmp from NCBI)
           -force     =&gt; 1 to replace current indexes even if they exist
</pre> <h3>Bio::DB::Taxonomy interface implementation</h3> <h3>get_num_taxa</h3>
<pre> Title   : get_num_taxa
 Usage   : my $num = $db-&gt;get_num_taxa();
 Function: Get the number of taxa stored in the database.
 Returns : A number
 Args    : None
</pre> <h3>get_taxon</h3>
<pre> Title   : get_taxon
 Usage   : my $taxon = $db-&gt;get_taxon(-taxonid =&gt; $taxonid)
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
 Args    : string representing taxon's name
</pre> <h3>get_Children_Taxids</h3>
<pre> Title   : get_Children_Taxids
 Usage   : my @childrenids = $db-&gt;get_Children_Taxids 
 Function: Get the ids of the children of a node in the taxonomy
 Returns : Array of Ids
 Args    : Bio::Taxon or a taxon_id
 Status  : deprecated (use each_Descendent())
</pre> <h3>ancestor</h3>
<pre> Title   : ancestor
 Usage   : my $ancestor_taxon = $db-&gt;ancestor($taxon)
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
</pre> <h3>Helper methods</h3> <h3>index_directory</h3>
<pre> Title   : index_directory
 Function : Get/set the location that index files are stored. (this module
           will index the supplied database)
 Usage   : $obj-&gt;index_directory($newval)
 Returns : value of index_directory (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
