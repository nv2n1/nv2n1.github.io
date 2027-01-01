---
title: "Bio::Taxon(3)"
name: "bio-taxon"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-taxon/"
description: "Bio::Taxon – A node in a represented taxonomy"
---

<p>Bio::Taxon – A node in a represented taxonomy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Taxon;
  # Typically you will get a Taxon from a Bio::DB::Taxonomy object
  # but here is how you initialize one
  my $taxon = Bio::Taxon-&gt;new(-name      =&gt; $name,
                              -id        =&gt; $id,
                              -rank      =&gt; $rank,
                              -division  =&gt; $div);
  # Get one from a database
  my $dbh = Bio::DB::Taxonomy-&gt;new(-source   =&gt; 'flatfile',
                                   -directory=&gt; '/tmp',
                                   -nodesfile=&gt; '/path/to/nodes.dmp',
                                   -namesfile=&gt; '/path/to/names.dmp');
  my $human = $dbh-&gt;get_taxon(-name =&gt; 'Homo sapiens');
  $human = $dbh-&gt;get_taxon(-taxonid =&gt; '9606');
  print "id is ", $human-&gt;id, "\n"; # 9606
  print "rank is ", $human-&gt;rank, "\n"; # species
  print "scientific name is ", $human-&gt;scientific_name, "\n"; # Homo sapiens
  print "division is ", $human-&gt;division, "\n"; # Primates
  my $mouse = $dbh-&gt;get_taxon(-name =&gt; 'Mus musculus');
  # You can quickly make your own lineages with the list database
  my @ranks = qw(superkingdom class genus species);
  my @h_lineage = ('Eukaryota', 'Mammalia', 'Homo', 'Homo sapiens');
  my $list_dbh = Bio::DB::Taxonomy-&gt;new(-source =&gt; 'list', -names =&gt; \@h_lineage,
                                                           -ranks =&gt; \@ranks);
  $human = $list_dbh-&gt;get_taxon(-name =&gt; 'Homo sapiens');
  my @names = $human-&gt;common_names; # @names is empty
  $human-&gt;common_names('woman');
  @names = $human-&gt;common_names; # @names contains woman
  # You can switch to another database when you need more information
  my $entrez_dbh = Bio::DB::Taxonomy-&gt;new(-source =&gt; 'entrez');
  $human-&gt;db_handle($entrez_dbh);
  @names = $human-&gt;common_names; # @names contains woman, human, man
  # Since Bio::Taxon implements Bio::Tree::NodeI, we have access to those
  # methods (and can manually create our own taxa and taxonomy without the use
  # of any database)
  my $homo = $human-&gt;ancestor;
  # Though be careful with each_Descendent - unless you add_Descendent()
  # yourself, you won't get an answer because unlike for ancestor(), Bio::Taxon
  # does not ask the database for the answer. You can ask the database yourself
  # using the same method:
  ($human) = $homo-&gt;db_handle-&gt;each_Descendent($homo);
  # We can also take advantage of Bio::Tree::Tree* methods:
  # a) some methods are available with just an empty tree object
  use Bio::Tree::Tree;
  my $tree_functions = Bio::Tree::Tree-&gt;new();
  my @lineage = $tree_functions-&gt;get_lineage_nodes($human);
  my $lineage = $tree_functions-&gt;get_lineage_string($human);
  my $lca = $tree_functions-&gt;get_lca($human, $mouse);
  # b) for other methods, create a tree using your Taxon object
  my $tree = Bio::Tree::Tree-&gt;new(-node =&gt; $human);
  my @taxa = $tree-&gt;get_nodes;
  $homo = $tree-&gt;find_node(-rank =&gt; 'genus');
  # Normally you can't get the lca of a list-database derived Taxon and an
  # entrez or flatfile-derived one because the two different databases might
  # have different roots and different numbers of ranks between the root and the
  # taxa of interest. To solve this, make a tree of the Taxon with the more
  # detailed lineage and splice out all the taxa that won't be in the lineage of
  # your other Taxon:
  my $entrez_mouse = $entrez_dbh-&gt;get_taxon(-name =&gt; 'Mus musculus');
  my $list_human = $list_dbh-&gt;get_taxon(-name =&gt; 'Homo sapiens');
  my $mouse_tree = Bio::Tree::Tree-&gt;new(-node =&gt; $entrez_mouse);
  $mouse_tree-&gt;splice(-keep_rank =&gt; \@ranks);
  $lca = $mouse_tree-&gt;get_lca($entrez_mouse, $list_human);</code></pre><h2>DESCRIPTION</h2>
<p>This is the next generation (for Bioperl) of representing Taxonomy information. Previously all information was managed by a single object called Bio::Species. This new implementation allows representation of the intermediate nodes not just the species nodes and can relate their connections.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org (original Bio::Taxonomy::Node) Juguang Xiao, juguang@tll.org.sg Gabriel Valiente, valiente@lsi.upc.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Taxonomy::Node-&gt;new();
 Function: Builds a new Bio::Taxonomy::Node object 
 Returns : an instance of Bio::Taxonomy::Node
 Args    : -dbh               =&gt; a reference to a Bio::DB::Taxonomy object
                                 [no default]
           -name              =&gt; a string representing the taxon name
                                 (scientific name)
           -id                =&gt; human readable id - typically NCBI taxid
           -ncbi_taxid        =&gt; same as -id, but explicitly say that it is an
                                 NCBI taxid
           -rank              =&gt; node rank (one of 'species', 'genus', etc)
           -common_names      =&gt; array ref of all common names
           -division          =&gt; 'Primates', 'Rodents', etc
           -genetic_code      =&gt; genetic code table number
           -mito_genetic_code =&gt; mitochondrial genetic code table number
           -create_date       =&gt; date created in database
           -update_date       =&gt; date last updated in database
           -pub_date          =&gt; date published in database
</pre> <h2>Bio::IdentifiableI interface</h2>
<p>Also see Bio::IdentifiableI</p> <h3>version</h3>
<pre> Title   : version
 Usage   : $taxon-&gt;version($newval)
 Returns : value of version (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>authority</h3>
<pre> Title   : authority
 Usage   : $taxon-&gt;authority($newval)
 Returns : value of authority (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>namespace</h3>
<pre> Title   : namespace
 Usage   : $taxon-&gt;namespace($newval)
 Returns : value of namespace (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h2>Bio::Taxonomy::Node implementation</h2> <h3>db_handle</h3>
<pre> Title   : db_handle
 Usage   : $taxon-&gt;db_handle($newval)
 Function: Get/Set Bio::DB::Taxonomy Handle
 Returns : value of db_handle (a scalar) (Bio::DB::Taxonomy object)
 Args    : on set, new value (a scalar, optional) Bio::DB::Taxonomy object
</pre>
<p>Also see Bio::DB::Taxonomy</p> <h3>rank</h3>
<pre> Title   : rank
 Usage   : $taxon-&gt;rank($newval)
 Function: Get/set rank of this Taxon, 'species', 'genus', 'order', etc...
 Returns : value of rank (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : $taxon-&gt;id($newval)
 Function: Get/Set id (NCBI Taxonomy ID in most cases); object_id() and
           ncbi_taxid() are synonyms of this method.
 Returns : id (a scalar)
 Args    : none to get, OR scalar to set
</pre> <h3>ncbi_taxid</h3>
<pre> Title   : ncbi_taxid
 Usage   : $taxon-&gt;ncbi_taxid($newval)
 Function: Get/Set the NCBI Taxonomy ID; This actually sets the id() but only
           returns an id when ncbi_taxid has been explictely set with this
           method.
 Returns : id (a scalar)
 Args    : none to get, OR scalar to set
</pre> <h3>parent_id</h3>
<pre> Title   : parent_id
 Usage   : $taxon-&gt;parent_id()
 Function: Get parent ID, (NCBI Taxonomy ID in most cases);
           parent_taxon_id() is a synonym of this method.
 Returns : value of parent_id (a scalar)
 Args    : none
</pre> <h3>trusted_parent_id</h3>
<pre> Title   : trusted_parent_id
 Usage   : $taxon-&gt;trusted_parent_id()
 Function: If the parent_id is explicitly set, trust it
 Returns : simple boolean value (whether or not it has been set)
 Args    : none
 Notes   : Previously, the parent_id method was to be deprecated in favor of
           using ancestor(). However this removes one key optimization point,
           namely when an implementation has direct access to the taxon's
           parent ID when retrieving the information for the taxon ID.  This
           method is in place so implementations can choose to (1) check whether
           the parent_id is set and (2) trust that the implementation (whether
           it is self or another implementation) set the parent_id correctly.
</pre> <h3>genetic_code</h3>
<pre> Title   : genetic_code
 Usage   : $taxon-&gt;genetic_code($newval)
 Function: Get/set genetic code table
 Returns : value of genetic_code (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>mitochondrial_genetic_code</h3>
<pre> Title   : mitochondrial_genetic_code
 Usage   : $taxon-&gt;mitochondrial_genetic_code($newval)
 Function: Get/set mitochondrial genetic code table
 Returns : value of mitochondrial_genetic_code (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>create_date</h3>
<pre> Title   : create_date
 Usage   : $taxon-&gt;create_date($newval)
 Function: Get/Set Date this node was created (in the database)
 Returns : value of create_date (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>update_date</h3>
<pre> Title   : update_date
 Usage   : $taxon-&gt;update_date($newval)
 Function: Get/Set Date this node was updated (in the database)
 Returns : value of update_date (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>pub_date</h3>
<pre> Title   : pub_date
 Usage   : $taxon-&gt;pub_date($newval)
 Function: Get/Set Date this node was published (in the database)
 Returns : value of pub_date (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ancestor</h3>
<pre> Title   : ancestor
 Usage   : my $ancestor_taxon = $taxon-&gt;ancestor()
 Function: Retrieve the ancestor taxon. Normally the database is asked what the
           ancestor is.
           If you manually set the ancestor (or you make a Bio::Tree::Tree with
           this object as an argument to new()), the database (if any) will not
           be used for the purposes of this method.
           To restore normal database behaviour, call ancestor(undef) (which
           would remove this object from the tree), or request this taxon again
           as a new Taxon object from the database.
 Returns : Bio::Taxon
 Args    : none
</pre> <h3>get_Parent_Node</h3>
<pre> Title   : get_Parent_Node
 Function: Synonym of ancestor()
 Status  : deprecated
</pre> <h3>each_Descendent</h3>
<pre> Title   : each_Descendent
 Usage   : my @taxa = $taxon-&gt;each_Descendent();
 Function: Get all the descendents for this Taxon (but not their descendents,
           ie. not a recursive fetchall). get_Children_Nodes() is a synonym of
           this method.
           Note that this method never asks the database for the descendents;
           it will only return objects you have manually set with
           add_Descendent(), or where this was done for you by making a
           Bio::Tree::Tree with this object as an argument to new().
           To get the database descendents use
           $taxon-&gt;db_handle-&gt;each_Descendent($taxon).
 Returns : Array of Bio::Taxon objects
 Args    : optionally, when you have set your own descendents, the string
           &quot;height&quot;, &quot;creation&quot;, &quot;alpha&quot;, &quot;revalpha&quot;, or coderef to be used to
           sort the order of children nodes.
</pre> <h3>get_Children_Nodes</h3>
<pre> Title   : get_Children_Nodes
 Function: Synonym of each_Descendent()
 Status  : deprecated
</pre> <h3>name</h3>
<pre>  Title:    name
  Usage:    $taxon-&gt;name('scientific', 'Homo sapiens');
            $taxon-&gt;name('common', 'human', 'man');
            my @names = @{$taxon-&gt;name('common')};
  Function: Get/set the names. node_name(), scientific_name() and common_names()
            are shorthands to name('scientific'), name('scientific') and
            name('common') respectively.
  Returns:  names (a array reference)
  Args:     Arg1 =&gt; the name_class. You can assign any text, but the words
                'scientific' and 'common' have the special meaning, as
                scientific name and common name, respectively. 'scientific' and
                'division' are treated specially, allowing only the first value
                in the Arg2 list to be set.
            Arg2 ... =&gt; list of names
</pre> <h3>node_name</h3>
<pre> Title   : node_name
 Usage   : $taxon-&gt;node_name($newval)
 Function: Get/set the name of this taxon (node), typically the scientific name
           of the taxon, eg. 'Primate' or 'Homo'; scientific_name() is a synonym
           of this method.
 Returns : value of node_name (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>common_names</h3>
<pre> Title   : common_names
 Usage   : $taxon-&gt;common_names($newval)
 Function: Get/add the other names of this taxon, typically the genbank common
           name and others, eg. 'Human' and 'man'. common_name() is a synonym
           of this method.
 Returns : array of names in list context, one of those names in scalar context
 Args    : on add, new list of names (scalars, optional)
</pre> <h3>division</h3>
<pre> Title   : division
 Usage   : $taxon-&gt;division($newval)
 Function: Get/set the division this taxon belongs to, eg. 'Primates' or
           'Bacteria'.
 Returns : value of division (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>remove_Descendent</h3>
<pre> Title   : remove_Descendent
 Usage   : $node-&gt;remove_Descedent($node_foo);
 Function: Removes a specific node from being a Descendent of this node
 Returns : nothing
 Args    : An array of Bio::Node::NodeI objects which have been previously
           passed to the add_Descendent call of this object.
</pre>
