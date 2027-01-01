---
title: "Bio::Ontology::TermI(3)"
name: "bio-ontology-termi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-termi/"
description: "Bio::Ontology::TermI – interface for ontology terms"
---

<p>Bio::Ontology::TermI – interface for ontology terms</p> <h2>SYNOPSIS</h2>
<pre><code>  #get Bio::Ontology::TermI somehow.
  print $term-&gt;identifier(), "\n";
  print $term-&gt;name(), "\n";
  print $term-&gt;definition(), "\n";
  print $term-&gt;is_obsolete(), "\n";
  print $term-&gt;comment(), "\n";
  foreach my $synonym ( $term-&gt;get_synonyms() ) {
      print $synonym, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is &quot;dumb&quot; interface for ontology terms providing basic methods (it provides no functionality related to graphs).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods.</p> <h3>identifier</h3>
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
 Usage   : $ont = $term-&gt;ontology();
           or 
           $term-&gt;ontology( $ont );
 Function: Get the ontology this term is in.
           An implementation may not permit the value of this
           attribute to be changed once it is set, since that may have
           serious consequences (note that with the ontology in hand
           you can query for all related terms etc).
           Note for implementors: you will almost certainly have to
           take special precaution in order not to create cyclical
           references in memory.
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
 Usage   : @aliases = $term-&gt;get_synonyms();
 Function: Returns a list of aliases of this Term.
           If an implementor of this interface permits modification of
           this array property, the class should define at least
           methods add_synonym() and remove_synonyms(), with obvious
           functionality.
 Returns : A list of aliases [array of [scalar]].
 Args    :
</pre> <h3>get_dblinks</h3>
<pre> Title   : get_dblinks()
 Usage   : @ds = $term-&gt;get_dblinks();
 Function: Returns a list of each dblink of this term.
           If an implementor of this interface permits modification of
           this array property, the class should define at least
           methods add_dblink() and remove_dblinks(), with obvious
           functionality.
 Returns : A list of dblinks [array of [scalars]].
 Args    : 
 Note    : This has been deprecated in favor of get_dbxrefs()
</pre> <h3>get_dbxrefs</h3>
<pre> Title   : get_dbxrefs()
 Usage   : @ds = $term-&gt;get_dbxrefs();
 Function: Returns a list of each link for this term.
           If an implementor of this interface permits modification of
           this array property, the class should define at least
           methods add_dbxref() and remove_dbxrefs(), with obvious
           functionality.
 Returns : A list of dblinks.  This can return a mixed 'bag' of scalars and
           L&lt;Bio::Annotation::DBLink&gt; instances, or specific subgroups
           can be returned based on passed arguments
 Args    : implementation-specific
</pre> <h3>get_secondary_ids</h3>
<pre> Title   : get_secondary_ids
 Usage   : @ids = $term-&gt;get_secondary_ids();
 Function: Returns a list of secondary identifiers of this Term.
           Secondary identifiers mostly originate from merging terms,
           or possibly also from splitting terms.
           If an implementor of this interface permits modification of
           this array property, the class should define at least
           methods add_secondary_id() and remove_secondary_ids(), with
           obvious functionality.
 Returns : A list of secondary identifiers [array of [scalar]]
 Args    :
</pre> <h2>Deprecated methods</h2>
<p>Used for looking up the methods that supersedes them.</p> <h3>category</h3>
<pre> Title   : category
 Usage   :
 Function: This method is deprecated. Use ontology() instead. We provide
           an implementation here that preserves backwards compatibility,
           but if you do not have legacy code using it you should not be
           calling this method.
 Example :
 Returns :
 Args    :
</pre>
