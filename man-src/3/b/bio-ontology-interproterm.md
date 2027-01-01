---
title: "Bio::Ontology::InterProTerm(3)"
name: "bio-ontology-interproterm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-interproterm/"
description: "Bio::Ontology::InterProTerm – Implementation of InterProI term interface"
---

<p>Bio::Ontology::InterProTerm – Implementation of InterProI term interface</p> <h2>SYNOPSIS</h2>
<pre><code>  my $term = Bio::Ontology::InterProTerm-&gt;new( 
        -interpro_id =&gt; "IPR000001",
                  -name =&gt; "Kringle",
                  -definition =&gt; "Kringles are autonomous structural domains ...",
                  -ontology =&gt; "Domain"
                                             );
  print $term-&gt;interpro_id(), "\n";
  print $term-&gt;name(), "\n";
  print $term-&gt;definition(), "\n";
  print $term-&gt;is_obsolete(), "\n";
  print $term-&gt;ontology-&gt;name(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple extension of Bio::Ontology::Term for InterPro terms.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Peter Dimitrov</h2>
<p>Email dimitrov@gnf.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $term = Bio::Ontology::InterProTerm-&gt;new( -interpro_id =&gt; &quot;IPR000002&quot;,
                                                     -name =&gt; &quot;Cdc20/Fizzy&quot;,
                                                     -definition =&gt; &quot;The Cdc20/Fizzy region is almost always ...&quot;,
                                                     -ontology =&gt; &quot;Domain&quot;
                                                   );
 Function: Creates a new Bio::Ontology::InterProTerm.
 Example :
 Returns : A new Bio::Ontology::InterProTerm object.
 Args    :
  -interpro_id =&gt; the InterPro ID of the term. Has the form IPRdddddd, where dddddd is a zero-padded six digit number
  -name =&gt; the name of this InterPro term [scalar]
  -definition =&gt; the definition/abstract of this InterPro term [scalar]
  -ontology =&gt; ontology of InterPro terms [Bio::Ontology::OntologyI]
  -comment =&gt; a comment [scalar]
</pre> <h3>init</h3>
<pre> Title   : init
 Usage   : $term-&gt;init();
 Function: Initializes this InterProTerm to all &quot;&quot; and empty lists.
 Example :
 Returns : 
 Args    :
</pre> <h3>_check_interpro_id</h3>
<pre> Title   : _check_interpro_id
 Usage   :
 Function: Performs simple check in order to validate that its argument has the form IPRdddddd, where dddddd is a zero-padded six digit number.
 Example :
 Returns : Returns its argument if valid, otherwise throws exception.
 Args    : String
</pre> <h3>interpro_id</h3>
<pre> Title   : interpro_id
 Usage   : $obj-&gt;interpro_id($newval)
 Function: Set/get for the interpro_id of this InterProTerm
 Example : 
 Returns : value of interpro_id (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h3>short_name</h3>
<pre> Title   : short_name
 Usage   : $obj-&gt;short_name($newval)
 Function: Set/get for the short name of this InterProTerm.
 Example : 
 Returns : value of short_name (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h3>protein_count</h3>
<pre> Title   : protein_count
 Usage   : $obj-&gt;protein_count($newval)
 Function: Set/get for the protein count of this InterProTerm.
 Example : 
 Returns : value of protein_count (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h3>get_references</h3>
<pre> Title   : get_references
 Usage   :
 Function: Get the references for this InterPro term.
 Example :
 Returns : An array of L&lt;Bio::Annotation::Reference&gt; objects
 Args    :
</pre> <h3>add_reference</h3>
<pre> Title   : add_reference
 Usage   :
 Function: Add one or more references to this InterPro term.
 Example :
 Returns : 
 Args    : One or more L&lt;Bio::Annotation::Reference&gt; objects.
</pre> <h3>remove_references</h3>
<pre> Title   : remove_references
 Usage   :
 Function: Remove all references for this InterPro term.
 Example :
 Returns : The list of previous references as an array of
           L&lt;Bio::Annotation::Reference&gt; objects.
 Args    :
</pre> <h3>get_members</h3>
<pre> Title   : get_members
 Usage   : @arr = get_members()
 Function: Get the list of member(s) for this object.
 Example :
 Returns : An array of Bio::Annotation::DBLink objects
 Args    :
</pre> <h3>add_member</h3>
<pre> Title   : add_member
 Usage   :
 Function: Add one or more member(s) to this object.
 Example :
 Returns : 
 Args    : One or more Bio::Annotation::DBLink objects.
</pre> <h3>remove_members</h3>
<pre> Title   : remove_members
 Usage   :
 Function: Remove all members for this class.
 Example :
 Returns : The list of previous members as an array of
           Bio::Annotation::DBLink objects.
 Args    :
</pre> <h3>get_examples</h3>
<pre> Title   : get_examples
 Usage   : @arr = get_examples()
 Function: Get the list of example(s) for this object.
           This is an element of the InterPro xml schema.
 Example :
 Returns : An array of Bio::Annotation::DBLink objects
 Args    :
</pre> <h3>add_example</h3>
<pre> Title   : add_example
 Usage   :
 Function: Add one or more example(s) to this object.
           This is an element of the InterPro xml schema.
 Example :
 Returns : 
 Args    : One or more Bio::Annotation::DBLink objects.
</pre> <h3>remove_examples</h3>
<pre> Title   : remove_examples
 Usage   :
 Function: Remove all examples for this class.
           This is an element of the InterPro xml schema.
 Example :
 Returns : The list of previous examples as an array of
           Bio::Annotation::DBLink objects.
 Args    :
</pre> <h3>get_external_documents</h3>
<pre> Title   : get_external_documents
 Usage   : @arr = get_external_documents()
 Function: Get the list of external_document(s) for this object.
           This is an element of the InterPro xml schema.
 Example :
 Returns : An array of Bio::Annotation::DBLink objects
 Args    :
</pre> <h3>add_external_document</h3>
<pre> Title   : add_external_document
 Usage   :
 Function: Add one or more external_document(s) to this object.
           This is an element of the InterPro xml schema.
 Example :
 Returns : 
 Args    : One or more Bio::Annotation::DBLink objects.
</pre> <h3>remove_external_documents</h3>
<pre> Title   : remove_external_documents
 Usage   :
 Function: Remove all external_documents for this class.
           This is an element of the InterPro xml schema.
 Example :
 Returns : The list of previous external_documents as an array of
           Bio::Annotation::DBLink objects.
 Args    :
</pre> <h3>class_list</h3>
<pre> Title   : class_list
 Usage   : $obj-&gt;class_list($newval)
 Function: Set/get for class list element of the InterPro xml schema
 Example : 
 Returns : reference to an array of Bio::Annotation::DBLink objects
 Args    : reference to an array of Bio::Annotation::DBLink objects
</pre> <h3>to_string</h3>
<pre> Title   : to_string()
 Usage   : print $term-&gt;to_string();
 Function: to_string method for InterPro terms.
 Returns : A string representation of this InterPro term.
 Args    :
</pre> <h2>Deprecated methods</h2>
<p>These are here for backwards compatibility.</p> <h3>secondary_ids</h3>
<pre> Title   : secondary_ids
 Usage   : $obj-&gt;secondary_ids($newval)
 Function: This is deprecated. Use get_secondary_ids() or 
           add_secondary_id() instead.
 Example : 
 Returns : reference to an array of strings
 Args    : reference to an array of strings
</pre>
