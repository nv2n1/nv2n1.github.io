---
title: "Bio::DB::Taxonomy::entrez(3)"
name: "bio-db-taxonomy-entrez"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-taxonomy-entrez/"
description: "Bio::DB::Taxonomy::entrez – Taxonomy Entrez driver"
---

<p>Bio::DB::Taxonomy::entrez – Taxonomy Entrez driver</p> <h2>SYNOPSIS</h2>
<p># Do not use this object directly, rather through the Bio::DB::Taxonomy # interface</p><pre><code>  use Bio::DB::Taxonomy;
  my $db = Bio::DB::Taxonomy-&gt;new(-source =&gt; 'entrez');
  my $taxonid = $db-&gt;get_taxonid('Homo sapiens');
  my $node   = $db-&gt;get_Taxonomy_Node(-taxonid =&gt; $taxonid);
  my $gi = 71836523;
  my $node = $db-&gt;get_Taxonomy_Node(-gi =&gt; $gi, -db =&gt; 'protein');
  print $node-&gt;binomial, "\n";
  my ($species,$genus,$family) =  $node-&gt;classification;
  print "family is $family\n";
  # Can also go up 4 levels
  my $p = $node;
  for ( 1..4 ) {
    $p = $db-&gt;get_Taxonomy_Node(-taxonid =&gt; $p-&gt;parent_id);
  }
  print $p-&gt;rank, " ", ($p-&gt;classification)[0], "\n";
  # could then classify a set of BLAST hits based on their GI numbers
  # into taxonomic categories.</code></pre><p>It is not currently possibly to query a node for its children so we cannot completely replace the advantage of the flatfile Bio::DB::Taxonomy::flatfile module.</p><h2>DESCRIPTION</h2>
<p>A driver for querying NCBI Entrez Taxonomy database.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::DB::Taxonomy::entrez-&gt;new();
 Function: Builds a new Bio::DB::Taxonomy::entrez object
 Returns : an instance of Bio::DB::Taxonomy::entrez
 Args    : -location =&gt; URL to Entrez (if you want to override the default)
           -params   =&gt; Hashref of URL params if you want to override the
                        default
</pre> <h3>get_num_taxa</h3>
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
            OR
           To retrieve a taxonomy node for a GI number provide the -gi option
           with the gi number and -db with either 'nucleotide' or 'protein' to
           define the db.
            AND optionally,
           -full    =&gt; 1 (to force retrieval of full information - sometimes
                          minimal information about your taxon may have been
                          cached, which is normally used to save database
                          accesses)
</pre> <h3>get_taxonids</h3>
<pre> Title   : get_taxonids
 Usage   : my $taxonid = $db-&gt;get_taxonids('Homo sapiens');
 Function: Searches for a taxonid (typically ncbi_taxon_id) based on a query
           string. Note that multiple taxonids can match to the same supplied
           name.
 Returns : array of integer ids in list context, one of these in scalar context
 Args    : string representing taxon's name
</pre> <h3>ancestor</h3>
<pre> Title   : ancestor
 Usage   : my $ancestor_taxon = $db-&gt;ancestor($taxon)
 Function: Retrieve the ancestor taxon of a supplied Taxon from the database.
           Note that unless the ancestor has previously been directly
           requested with get_taxon(), the returned Taxon object will only have
           a minimal amount of information.
 Returns : Bio::Taxon
 Args    : Bio::Taxon (that was retrieved from this database)
</pre> <h3>each_Descendent</h3>
<pre> Title   : each_Descendent
 Usage   : my @taxa = $db-&gt;each_Descendent($taxon);
 Function: Get all the descendents of the supplied Taxon (but not their
           descendents, ie. not a recursive fetchall).
           Note that this implementation is unable to return a taxon that
           hasn't previously been directly fetched with get_taxon(), or wasn't
           an ancestor of such a fetch.
 Returns : Array of Bio::Taxon objects
 Args    : Bio::Taxon (that was retrieved from this database)
</pre> <h3>Some Get/Setter methods</h3> <h3>entrez_url</h3>
<pre> Title   : entrez_url
 Usage   : $obj-&gt;entrez_url($newval)
 Function: Get/set entrez URL
 Returns : value of entrez url (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>entrez_params</h3>
<pre> Title   : entrez_params
 Usage   : $obj-&gt;entrez_params($newval)
 Function: Get/set entrez params
 Returns : value of entrez_params (a hashref)
 Args    : on set, new value Hashref
</pre> <h3>Bio::DB::WebBase methods</h3> <h3>proxy_string</h3>
<pre> Title   : proxy_string
 Usage   : my $proxy_string = $self-&gt;proxy_string($protocol)
 Function: Get the proxy string (plus user/pass )
 Returns : string
 Args    : protocol ('http' or 'ftp'), default 'http'
</pre> <h3>proxy</h3>
<pre> Title   : proxy
 Usage   : $httpproxy = $db-&gt;proxy('http')  or
           $db-&gt;proxy(['http','ftp'], 'http://myproxy' )
 Function: Get/Set a proxy for use of proxy
 Returns : a string indicating the proxy
 Args    : $protocol : an array ref of the protocol(s) to set/get
           $proxyurl : url of the proxy to use for the specified protocol
           $username : username (if proxy requires authentication)
           $password : password (if proxy requires authentication)
</pre> <h3>authentication</h3>
<pre> Title   : authentication
 Usage   : $db-&gt;authentication($user,$pass)
 Function: Get/Set authentication credentials
 Returns : Array of user/pass
 Args    : Array or user/pass
</pre>
