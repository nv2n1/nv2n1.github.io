---
title: "Bio::Annotation::OntologyTerm(3)"
name: "bio-annotation-ontologyterm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-ontologyterm/"
description: "Bio::Annotation::OntologyTerm – An ontology term adapted to AnnotationI"
---

<p>Bio::Annotation::OntologyTerm – An ontology term adapted to AnnotationI</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Annotation::OntologyTerm;
   use Bio::Annotation::Collection;
   use Bio::Ontology::Term;
   my $coll = Bio::Annotation::Collection-&gt;new();
   # this also implements a tag/value pair, where tag _and_ value are treated
   # as ontology terms
   my $annterm = Bio::Annotation::OntologyTerm-&gt;new(-label =&gt; 'ABC1',
                                                   -tagname =&gt; 'Gene Name');
   # ontology terms can be added directly - they implicitly have a tag
   $coll-&gt;add_Annotation($annterm);
   # implementation is by composition - you can get/set the term object
   # e.g.
   my $term = $annterm-&gt;term(); # term is-a Bio::Ontology::TermI
   print "ontology term ",$term-&gt;name()," (ID ",$term-&gt;identifier(),
         "), ontology ",$term-&gt;ontology()-&gt;name(),"\n";
   $term = Bio::Ontology::Term-&gt;new(-name =&gt; 'ABC2',
                                    -ontology =&gt; 'Gene Name');
   $annterm-&gt;term($term);</code></pre><h2>DESCRIPTION</h2>
<p>Ontology term annotation object</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $sv = Bio::Annotation::OntologyTerm-&gt;new();
 Function: Instantiate a new OntologyTerm object
 Returns : Bio::Annotation::OntologyTerm object
 Args    : -term =&gt; $term to initialize the term data field [optional]
           Most named arguments that Bio::Ontology::Term accepts will work
           here too. -label is a synonym for -name, -tagname is a synonym for
           -ontology.
</pre> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   : my $text = $obj-&gt;as_text
 Function: Returns a textual representation of the annotation that
           this object holds. Presently, it is tag name, name of the
           term, and the is_obsolete attribute concatenated togather
           with a delimiter (|).
 Returns : string
 Args    : none
</pre> <h3>display_text</h3>
<pre> Title   : display_text
 Usage   : my $str = $ann-&gt;display_text();
 Function: returns a string. Unlike as_text(), this method returns a string
           formatted as would be expected for te specific implementation.
           One can pass a callback as an argument which allows custom text
           generation; the callback is passed the current instance and any text
           returned
 Example :
 Returns : a string
 Args    : [optional] callback
</pre> <h3>hash_tree</h3>
<pre> Title   : hash_tree
 Usage   : my $hashtree = $value-&gt;hash_tree
 Function: For supporting the AnnotationI interface just returns the value
           as a hashref with the key 'value' pointing to the value
 Returns : hashrf
 Args    : none
</pre> <h3>tagname</h3>
<pre> Title   : tagname
 Usage   : $obj-&gt;tagname($newval)
 Function: Get/set the tagname for this annotation value.
           Setting this is optional. If set, it obviates the need to provide
           a tag to AnnotationCollection when adding this object.
           This is aliased to ontology() here.
 Example :
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Methods for Bio::Ontology::TermI compliance</h2> <h3>term</h3>
<pre> Title   : term
 Usage   : $obj-&gt;term($newval)
 Function: Get/set the Bio::Ontology::TermI implementing object.
           We implement TermI by composition, and this method sets/gets the
           object we delegate to.
 Example :
 Returns : value of term (a Bio::Ontology::TermI compliant object)
 Args    : new value (a Bio::Ontology::TermI compliant object, optional)
</pre> <h3>identifier</h3>
<pre> Title   : identifier
 Usage   : $term-&gt;identifier( &quot;0003947&quot; );
           or
           print $term-&gt;identifier();
 Function: Set/get for the identifier of this Term.
 Returns : The identifier [scalar].
 Args    : The identifier [scalar] (optional).
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : $term-&gt;name( &quot;N-acetylgalactosaminyltransferase&quot; );
           or
           print $term-&gt;name();
 Function: Set/get for the name of this Term.
 Returns : The name [scalar].
 Args    : The name [scalar] (optional).
</pre> <h3>definition</h3>
<pre> Title   : definition
 Usage   : $term-&gt;definition( &quot;Catalysis of ...&quot; );
           or
           print $term-&gt;definition();
 Function: Set/get for the definition of this Term.
 Returns : The definition [scalar].
 Args    : The definition [scalar] (optional).
</pre> <h3>ontology</h3>
<pre> Title   : ontology
 Usage   : $term-&gt;ontology( $top );
           or
           $top = $term-&gt;ontology();
 Function: Set/get for a relationship between this Term and
           another Term (e.g. the top level of the ontology).
 Returns : The ontology of this Term [TermI].
 Args    : The ontology of this Term [TermI or scalar -- which
           becomes the name of the category term] (optional).
</pre> <h3>is_obsolete</h3>
<pre> Title   : is_obsolete
 Usage   : $term-&gt;is_obsolete( 1 );
           or
           if ( $term-&gt;is_obsolete() )
 Function: Set/get for the obsoleteness of this Term.
 Returns : the obsoleteness [0 or 1].
 Args    : the obsoleteness [0 or 1] (optional).
</pre> <h3>comment</h3>
<pre> Title   : comment
 Usage   : $term-&gt;comment( &quot;Consider the term ...&quot; );
           or
           print $term-&gt;comment();
 Function: Set/get for an arbitrary comment about this Term.
 Returns : A comment.
 Args    : A comment (optional).
</pre> <h3>get_synonyms</h3>
<pre> Title   : get_synonyms()
 Usage   : @aliases = $term-&gt;get_synonyms();
 Function: Returns a list of aliases of this Term.
 Returns : A list of aliases [array of [scalar]].
 Args    :
</pre> <h3>add_synonym</h3>
<pre> Title   : add_synonym
 Usage   : $term-&gt;add_synonym( @asynonyms );
           or
           $term-&gt;add_synonym( $synonym );
 Function: Pushes one or more synonyms into the list of synonyms.
 Returns :
 Args    : One synonym [scalar] or a list of synonyms [array of [scalar]].
</pre> <h3>remove_synonyms</h3>
<pre> Title   : remove_synonyms()
 Usage   : $term-&gt;remove_synonyms();
 Function: Deletes (and returns) the synonyms of this Term.
 Returns : A list of synonyms [array of [scalar]].
 Args    :
</pre> <h3>get_dblinks</h3>
<pre> Title   : get_dblinks()
 Usage   : @ds = $term-&gt;get_dblinks();
 Function: Returns a list of each dblinks of this GO term.
 Returns : A list of dblinks [array of [scalars]].
 Args    :
 Note    : this is deprecated in favor of get_dbxrefs(), which works with strings
           or L&lt;Bio::Annotation::DBLink&gt; instances
</pre> <h3>get_dbxrefs</h3>
<pre> Title   : get_dbxrefs()
 Usage   : @ds = $term-&gt;get_dbxrefs();
 Function: Returns a list of each dblinks of this GO term.
 Returns : A list of dblinks [array of [scalars] or Bio::Annotation::DBLink instances].
 Args    :
</pre> <h3>add_dblink</h3>
<pre> Title   : add_dblink
 Usage   : $term-&gt;add_dblink( @dbls );
           or
           $term-&gt;add_dblink( $dbl );
 Function: Pushes one or more dblinks
           into the list of dblinks.
 Returns :
 Args    : One  dblink [scalar] or a list of
            dblinks [array of [scalars]].
 Note    : this is deprecated in favor of add_dbxref(), which works with strings
           or L&lt;Bio::Annotation::DBLink&gt; instances
</pre> <h3>add_dbxref</h3>
<pre> Title   : add_dbxref
 Usage   : $term-&gt;add_dbxref( @dbls );
           or
           $term-&gt;add_dbxref( $dbl );
 Function: Pushes one or more dblinks
           into the list of dblinks.
 Returns :
 Args    :
</pre> <h3>remove_dblinks</h3>
<pre> Title   : remove_dblinks()
 Usage   : $term-&gt;remove_dblinks();
 Function: Deletes (and returns) the definition references of this GO term.
 Returns : A list of definition references [array of [scalars]].
 Args    :
 Note    : this is deprecated in favor of remove_dbxrefs(), which works with strings
           or L&lt;Bio::Annotation::DBLink&gt; instances
</pre> <h3>remove_dbxrefs</h3>
<pre> Title   : remove_dbxrefs()
 Usage   : $term-&gt;remove_dbxrefs();
 Function: Deletes (and returns) the definition references of this GO term.
 Returns : A list of definition references [array of [scalars]].
 Args    :
</pre> <h3>get_secondary_ids</h3>
<pre> Title   : get_secondary_ids
 Usage   : @ids = $term-&gt;get_secondary_ids();
 Function: Returns a list of secondary identifiers of this Term.
           Secondary identifiers mostly originate from merging terms,
           or possibly also from splitting terms.
 Returns : A list of secondary identifiers [array of [scalar]]
 Args    :
</pre> <h3>add_secondary_id</h3>
<pre> Title   : add_secondary_id
 Usage   : $term-&gt;add_secondary_id( @ids );
           or
           $term-&gt;add_secondary_id( $id );
 Function: Adds one or more secondary identifiers to this term.
 Returns :
 Args    : One or more secondary identifiers [scalars]
</pre> <h3>remove_secondary_ids</h3>
<pre> Title   : remove_secondary_ids
 Usage   : $term-&gt;remove_secondary_ids();
 Function: Deletes (and returns) the secondary identifiers of this Term.
 Returns : The previous list of secondary identifiers [array of [scalars]]
 Args    :
</pre>
