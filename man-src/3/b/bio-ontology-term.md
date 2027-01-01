---
title: "Bio::Ontology::Term(3)"
name: "bio-ontology-term"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-term/"
description: "Bio::Ontology::Term – implementation of the interface for ontology terms"
---

<p>Bio::Ontology::Term – implementation of the interface for ontology terms</p> <h2>SYNOPSIS</h2>
<p>#get Bio::Ontology::TermI somehow.</p><pre><code>  print $term-&gt;identifier(), "\n";
  print $term-&gt;name(), "\n";
  print $term-&gt;definition(), "\n";
  print $term-&gt;is_obsolete(), "\n";
  print $term-&gt;comment(), "\n";
  foreach my $synonym ( $term-&gt;each_synonym() ) {
      print $synonym, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple implementation for ontology terms providing basic methods (it provides no functionality related to graphs). It implements the Bio::Ontology::TermI interface.</p>
<p>This class also implements Bio::IdentifiableI and Bio::DescribableI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Christian M. Zmasek</p>
<p>Email: czmasek-at-burnham.org or cmzmasek@yahoo.com</p>
<p>WWW: http://monochrome-effect.net/</p>
<p>Address:</p>

<pre>  Genomics Institute of the Novartis Research Foundation
  10675 John Jay Hopkins Drive
  San Diego, CA 92121
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $term = Bio::Ontology::Term-&gt;new(
                -identifier  =&gt; &quot;16847&quot;,
                -name        =&gt; &quot;1-aminocyclopropane-1-carboxylate synthase&quot;,
                -definition  =&gt; &quot;Catalysis of ...&quot;,
                -is_obsolete =&gt; 0,
                -comment     =&gt; &quot;&quot; );
 Function: Creates a new Bio::Ontology::Term.
 Returns : A new Bio::Ontology::Term object.
 Args    : -identifier            =&gt; the identifier of this term [scalar]
           -name                  =&gt; the name of this term [scalar]
           -definition            =&gt; the definition of this term [scalar]
           -ontology              =&gt; the ontology this term lives in
                                     (a Bio::Ontology::OntologyI object)
           -version               =&gt; version information [scalar]
           -is_obsolete           =&gt; the obsoleteness of this term [0 or 1]
           -comment               =&gt; a comment [scalar]
           -dblinks               =&gt; Bio::Annotation::DBLink objects
                                     [reference to array]
           -references            =&gt; Bio::Annotation::Reference objects
                                     [reference to array]
</pre>
<p>See Bio::Ontology::OntologyI, Bio::Annotation::Reference, Bio::Annotation::DBLink.</p> <h3>identifier</h3>
<pre> Title   : identifier
 Usage   : $term-&gt;identifier( &quot;GO:0003947&quot; );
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
 Usage   : $ont = $term-&gt;ontology();
           or
           $term-&gt;ontology( $ont );
 Function: Get the ontology this term is in.
           Note that with the ontology in hand you can query for all
           related terms etc.
 Returns : The ontology of this Term as a Bio::Ontology::OntologyI
           implementing object.
 Args    : On set, the  ontology of this Term as a Bio::Ontology::OntologyI
           implementing object or a string representing its name.
</pre>
<p>See Bio::Ontology::OntologyI.</p> <h3>version</h3>
<pre> Title   : version
 Usage   : $term-&gt;version( &quot;1.00&quot; );
           or
           print $term-&gt;version();
 Function: Set/get for version information.
 Returns : The version [scalar].
 Args    : The version [scalar] (optional).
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
<pre> Title   : get_synonyms
 Usage   : @aliases = $term-&gt;get_synonyms;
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
 Args    : A scalar indicating the context (optional).
           If omitted, all dblinks will be returned.
 Note    : deprecated method due to past use of mixed data types; use
           get_dbxrefs() instead, which handles both strings and DBLink
           instances
</pre> <h3>get_dbxrefs</h3>
<pre> Title   : get_dbxrefs()
 Usage   : @ds = $term-&gt;get_dbxrefs();
 Function: Returns a list of each link for this term.
           If an implementor of this interface permits modification of
           this array property, the class should define at least
           methods add_dbxref() and remove_dbxrefs(), with obvious
           functionality.
 Returns : A list of L&lt;Bio::Annotation::DBLink&gt; instances
 Args    : [optional] string which specifies context (default : returns all dbxrefs)
</pre> <h3>get_dblink_context</h3>
<pre>  Title   : get_dblink_context
  Usage   : @context = $term-&gt;get_dblink_context;
  Function: Return all context existing in Term
  Returns : a list of scalar
  Args    : [none]
  Note    : deprecated method due to past use of mixed data types; use
            get_dbxref_context() instead
</pre> <h3>get_dbxref_context</h3>
<pre>  Title   : get_dbxref_context
  Usage   : @context = $term-&gt;get_dbxref_context;
  Function: Return all context strings existing in Term
  Returns : a list of scalars
  Args    : [none]
</pre> <h3>add_dblink</h3>
<pre> Title   : add_dblink
 Usage   : $term-&gt;add_dblink( @dbls );
           or
           $term-&gt;add_dblink( $dbl );
 Function: Pushes one or more dblinks onto the list of dblinks.
 Returns :
 Args    : One or more L&lt;Bio::Annotation::DBLink&gt; instances
 Note    : deprecated method due to past use of mixed data types; use
           add_dbxref() instead, which handles both strings and
           DBLink instances
</pre> <h3>add_dbxref</h3>
<pre> Title   : add_dbxref
 Usage   : $term-&gt;add_dbxref( @dbls );
           or
           $term-&gt;add_dbxref( $dbl );
 Function: Pushes one or more dblinks onto the list of dblinks.
 Returns :
 Args    : -dbxrefs : array ref of Bio::Annotation::DBLink instances
           -context : string designating the context for the DBLink
                       (default : '_default' - contextless)
</pre> <h3>has_dblink</h3>
<pre>  Title   : has_dblink
  Usage   : $term-&gt;has_dblink($dblink);
  Function: Checks if a DBXref is already existing in the OBOterm object
  Return  : TRUE/FALSE
  Args    : [arg1] A DBxref identifier
  Note    : deprecated method due to past use of mixed data types; use
            has_dbxref() instead, which handles both strings and
            DBLink instances
</pre> <h3>has_dbxref</h3>
<pre>  Title   : has_dbxref
  Usage   : $term-&gt;has_dbxref($dbxref);
  Function: Checks if a dbxref string is already existing in the OBOterm object
  Return  : TRUE/FALSE
  Args    : [arg1] A DBxref identifier (string).
            Bio::Annotation::DBLink::display_text() is used for comparison
            against the string.
</pre> <h3>add_dblink_context</h3>
<pre>  Title   : add_dblink_context
  Usage   : $term-&gt;add_dblink_context($db, $context);
  Function: add a dblink with its context
  Return  : [none]
  Args    : [arg1] a Bio::Annotation::DBLink instance
            [arg2] a string for context; if omitted, the
                   default/context-less one will be used.
  Note    : deprecated method due to past use of mixed data types; use
            add_dbxref() instead
</pre> <h3>remove_dblinks</h3>
<pre> Title   : remove_dblinks()
 Usage   : $term-&gt;remove_dblinks();
 Function: Deletes (and returns) the definition references of this GO term.
 Returns : A list of definition references [array of [scalars]].
 Args    : Context. If omitted or equal to 'all', all dblinks
           will be removed.
 Note    : deprecated method due to past use of mixed data types; use
           remove_dblinks() instead, which handles both strings and
           DBLink instances
</pre> <h3>remove_dbxrefs</h3>
<pre> Title   : remove_dbxrefs()
 Usage   : $term-&gt;remove_dbxrefs();
 Function: Deletes (and returns) the definition references of this GO term.
 Returns : A list of definition references [array of [scalars]].
 Args    : Context. If omitted or equal to 'all', all dblinks
           will be removed.
</pre> <h3>get_references</h3>
<pre>  Title   : get_references
  Usage   : @references = $self-&gt;get_references
  Fuctnion: Returns a list of references
  Return  : A list of objects
  Args    : [none]
</pre> <h3>add_reference</h3>
<pre>  Title   : add_reference
  Usage   : $self-&gt;add_reference($reference);
            $self-&gt;add_reference($reference1, $reference2);
  Fuctnion: Add one or more references
  Returns : [none]
</pre> <h3>remove_references</h3>
<pre>  Title   : remove_references
  Usage   : $self-&gt;remove_references;
  Function: Deletes (and returns) all references
  Returns : A list of references
  Args    : [none]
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
</pre> <h2>Methods implementing Bio::IdentifiableI and Bio::DescribableI</h2> <h3>object_id</h3>
<pre> Title   : object_id
 Usage   : $string    = $obj-&gt;object_id()
 Function: a string which represents the stable primary identifier
           in this namespace of this object.
           This is a synonym for identifier().
 Returns : A scalar
</pre> <h3>authority</h3>
<pre> Title   : authority
 Usage   : $authority    = $obj-&gt;authority()
 Function: a string which represents the organisation which
           granted the namespace, written as the DNS name for
           organisation (eg, wormbase.org)
           This forwards to ontology()-&gt;authority(). Note that you
           cannot set the authority before having set the ontology or
           the namespace (which will set the ontology).
 Returns : A scalar
 Args    : on set, the new value (a scalar)
</pre> <h3>namespace</h3>
<pre> Title   : namespace
 Usage   : $string    = $obj-&gt;namespace()
 Function: A string representing the name space this identifier
           is valid in, often the database name or the name
           describing the collection.
           This forwards to ontology() (set mode) and
           ontology()-&gt;name() (get mode). I.e., setting the namespace
           will set the ontology to one matching that name in the
           ontology store, or to one newly created.
 Returns : A scalar
 Args    : on set, the new value (a scalar)
</pre> <h3>display_name</h3>
<pre> Title   : display_name
 Usage   : $string    = $obj-&gt;display_name()
 Function: A string which is what should be displayed to the user.
           The definition in Bio::DescribableI states that the
           string should not contain spaces. As this is not very
           sensible for ontology terms, we relax this here. The
           implementation just forwards to name().
 Returns : A scalar
 Args    : on set, the new value (a scalar)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $string    = $obj-&gt;description()
 Function: A text string suitable for displaying to the user a
           description. This string is likely to have spaces, but
           should not have any newlines or formatting - just plain
           text.
           This forwards to definition(). The caveat is that the text
           will often be longer for ontology term definitions than the
           255 characters stated in the definition in
           Bio::DescribableI.
 Returns : A scalar
 Args    : on set, the new value (a scalar)
</pre> <h2>Deprecated methods</h2>
<p>Used for looking up the methods that supersedes them.</p>
