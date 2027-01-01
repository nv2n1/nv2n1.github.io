---
title: "Bio::Ontology::GOterm(3)"
name: "bio-ontology-goterm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-goterm/"
description: "Bio::Ontology::GOterm – representation of GO terms"
---

<p>Bio::Ontology::GOterm – representation of GO terms</p> <h2>SYNOPSIS</h2>
<pre><code>  $term = Bio::Ontology::GOterm-&gt;new
    ( -go_id       =&gt; "GO:0016847",
      -name        =&gt; "1-aminocyclopropane-1-carboxylate synthase",
      -definition  =&gt; "Catalysis of ...",
      -is_obsolete =&gt; 0,
      -comment     =&gt; "" );
  $term-&gt;add_definition_references( @refs );
  $term-&gt;add_secondary_GO_ids( @ids );
  $term-&gt;add_aliases( @aliases );
  foreach my $dr ( $term-&gt;each_definition_reference() ) {
      print $dr, "\n";
  }
  # etc.</code></pre><h2>DESCRIPTION</h2>
<p>This is &quot;dumb&quot; class for GO terms (it provides no functionality related to graphs). Implements Bio::Ontology::TermI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : $term = Bio::Ontology::GOterm-&gt;new( 
       -go_id       =&gt; &quot;GO:0016847&quot;,
       -name        =&gt; &quot;1-aminocyclopropane-1-carboxylate synthase&quot;,
       -definition  =&gt; &quot;Catalysis of ...&quot;,
       -is_obsolete =&gt; 0,
       -comment     =&gt; &quot;&quot; );                   
 Function: Creates a new Bio::Ontology::GOterm.
 Returns : A new Bio::Ontology::GOterm object.
 Args    : -go_id         =&gt; the goid of this GO term [GO:nnnnnnn] 
                             or [nnnnnnn] (nnnnnnn is a zero-padded
                             integer of seven digits)
           -name          =&gt; the name of this GO term [scalar]
           -definition    =&gt; the definition of this GO term [scalar]  
           -ontology      =&gt; the ontology for this term (a
                             Bio::Ontology::OntologyI compliant object)
           -version       =&gt; version information [scalar]
           -is_obsolete   =&gt; the obsoleteness of this GO term [0 or 1]   
           -comment       =&gt; a comment [scalar]
</pre> <h3>init</h3>
<pre> Title   : init()
 Usage   : $term-&gt;init();   
 Function: Initializes this GOterm to all &quot;&quot; and empty lists.
 Returns : 
 Args    :
</pre> <h3>GO_id</h3>
<pre> Title   : GO_id
 Usage   : $term-&gt;GO_id( &quot;GO:0003947&quot; );
           or
           print $term-&gt;GO_id();
 Function: Set/get for the goid of this GO term.
           This is essentially an alias to identifier(), with added
           format checking.
 Returns : The goid [GO:nnnnnnn].
 Args    : The goid [GO:nnnnnnn] or [nnnnnnn] (nnnnnnn is a
           zero-padded integer of seven digits) (optional).
</pre> <h3>get_secondary_GO_ids</h3>
<pre> Title   : get_secondary_GO_ids
 Usage   : @ids = $term-&gt;get_secondary_GO_ids();
 Function: Returns a list of secondary goids of this Term.
           This is aliased to remove_secondary_ids().
 Returns : A list of secondary goids [array of [GO:nnnnnnn]]
           (nnnnnnn is a zero-padded integer of seven digits).
 Args    :
</pre> <h3>add_secondary_GO_id</h3>
<pre> Title   : add_secondary_GO_id
 Usage   : $term-&gt;add_secondary_GO_id( @ids );
           or
           $term-&gt;add_secondary_GO_id( $id );                  
 Function: Pushes one or more secondary goids into
           the list of secondary goids.
           This is aliased to remove_secondary_ids().
 Returns : 
 Args    : One secondary goid [GO:nnnnnnn or nnnnnnn] or a list
           of secondary goids [array of [GO:nnnnnnn or nnnnnnn]]
           (nnnnnnn is a zero-padded integer of seven digits).
</pre> <h3>remove_secondary_GO_ids</h3>
<pre> Title   : remove_secondary_GO_ids()
 Usage   : $term-&gt;remove_secondary_GO_ids();
 Function: Deletes (and returns) the secondary goids of this Term.
           This is aliased to remove_secondary_ids().
 Returns : A list of secondary goids [array of [GO:nnnnnnn]]
           (nnnnnnn is a zero-padded integer of seven digits).
 Args    :
</pre> <h3>to_string</h3>
<pre> Title   : to_string()
 Usage   : print $term-&gt;to_string();
 Function: to_string method for GO terms.
 Returns : A string representation of this GOterm.
 Args    :
</pre>
