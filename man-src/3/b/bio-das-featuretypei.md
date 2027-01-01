---
title: "Bio::Das::FeatureTypeI(3)"
name: "bio-das-featuretypei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-das-featuretypei/"
description: "Bio::Das::FeatureTypeI – Simple interface to Sequence Ontology feature types"
---

<p>Bio::Das::FeatureTypeI – Simple interface to Sequence Ontology feature types</p> <h2>SYNOPSIS</h2>
<pre><code>  # Get a Bio::Das::FeatureTypeI object from somewhere
  $term = $db-&gt;fetch....
  # Get the name of the term
  $definition = $term-&gt;name;
  # Get the accession of the term
  $accession = $term-&gt;accession;
  # Get the definition of the term
  $definition = $term-&gt;definition;
  # Get the parents of the term, optionally filtered by relationship
  @parents = $term-&gt;parents($relationship);
  # Get the children of the term, optionally filtered by relationship
  @children = $term-&gt;children($relationship);
  # Given a parent and child, returns their relationship, or undef if
  # not directly related
  $relationship = $parent-&gt;relationship($child);
  # Return true if two terms are identical
  $match = $term1-&gt;equals($term2);
  # Return true if $term2 is a descendent of $term1, optionally
  # filtering by relationship ("isa" assumed)
  $match = $term1-&gt;is_descendent($term2,$relationship);
  # Return true if $term2 is a parent of $term1, optionally
  # filtering by relationship ("isa" assumed)
  $match = $term1-&gt;is_parent($term2,$relationship);
  # Return true if $term2 is equal to $term1 or if $term2 descends
  # from term 1 via the "isa" relationship
  $match = $term1-&gt;match($term2);
  # Create a new term de novo
  $term = Bio::Das::FeatureTypeI-&gt;new(-name       =&gt; $name,
                                      -accession  =&gt; $accession,
                                      -definition =&gt; $definition);
  # Add a child to a term
  $term1-&gt;add_child($term2,$relationship);
  # Delete a child from a term
  $term1-&gt;delete_child($term2);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Das::FeatureTypeI is an interface to the Gene Ontology Consortium's Sequence Ontology (SO). The SO, like other ontologies, is a directed acyclic graph in which a child node may have multiple parents. The relationship between parent and child is one of a list of relationships. The SO currently recognizes two relationships &quot;isa&quot; and &quot;partof&quot;.</p>
<p>The intent of this interface is to interoperate with older software that uses bare strings to represent feature types. For this reason, the interface overloads the stringify (&quot;&quot;) and string equals (eq) operations.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bio.perl.org
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email lstein@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>
<p>this is somehow FUBAR, implementation classes cannot successfully inherit from Bio::Das::FeatureTypeI</p> <h3>name</h3>
<pre> Title   : name
 Usage   : $string = $term-&gt;name
 Function: return the term for the type
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>accession</h3>
<pre> Title   : accession
 Usage   : $string = $term-&gt;accession
 Function: return the accession number for the term
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>definition</h3>
<pre> Title   : definition
 Usage   : $string = $term-&gt;definition
 Function: return the human-readable definition for the term
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>parents</h3>
<pre> Title   : parents
 Usage   : @terms = $term-&gt;parents($relationship)
 Function: return parent terms
 Returns : list of Bio::Das::FeatureTypeI
 Args    : none
 Status  : Public
</pre>
<p>Returns the parents for the current term, empty if there are none. An optional relationship argument will return those parents that are related via the specified relationship type.</p>
<p>The relationship is one of &quot;isa&quot; or &quot;partof&quot;.</p> <h3>children</h3>
<pre> Title   : children
 Usage   : @terms = $term-&gt;children($relationship)
 Function: return children terms
 Returns : list of Bio::Das::FeatureTypeI
 Args    : none
 Status  : Public
</pre>
<p>Returns the children for the current term, empty if there are none. An optional relationship argument will return those children that are related via the specified relationship type.</p>
<p>The relationship is one of &quot;isa&quot; or &quot;partof&quot;.</p> <h3>relationship</h3>
<pre> Title   : relationship
 Usage   : $relationship = $parent-&gt;relationship($child)
 Function: return the relationship between a parent and a child
 Returns : one of &quot;isa&quot; or &quot;partof&quot;
 Args    : none
 Status  : Public
</pre>
<p>This method returns the relationship between a parent and one of its immediate descendents. It can return &quot;isa&quot;, &quot;partof&quot;, or undef if there is not a direct parent/child relationship (kissing cousins are *not* recognized).</p> <h3>equals</h3>
<pre> Title   : equals
 Usage   : $boolean = $term1-&gt;equals($term2)
 Function: return true if $term1 and $term2 are the same
 Returns : boolean
 Args    : second term
 Status  : Public
</pre>
<p>The two terms must be identical. In practice, this means that if term2 is a Bio::Das::FeatureI object, then its accession number must match the first term's accession number. Otherwise, if term2 is a bare string, then it must equal (in a case insensitive manner) the name of term1.</p>
<p>NOTE TO IMPLEMENTORS: This method is defined in terms of other methods, so does not need to be implemented.</p> <h3>is_descendent</h3>
<pre> Title   : is_descendent
 Usage   : $boolean = $term1-&gt;is_descendent($term2 [,$relationship])
 Function: return true of $term2 is a descendent of $term1
 Returns : boolean
 Args    : second term
 Status  : Public
</pre>
<p>This method returns true if $term2 descends from $term1. The operation traverses the tree. The traversal can be limited to the relationship type (&quot;isa&quot; or &quot;partof&quot;) if desired. $term2 can be a bare string, in which case the term names will be used as the basis for term matching (see <b>equals()</b>).</p>
<p>NOTE TO IMPLEMENTORS: this method is defined as the inverse of <b>is_parent()</b>. Do not implement it directly, but do implement <b>is_parent()</b>.</p> <h3>is_parent</h3>
<pre> Title   : is_parent
 Usage   : $boolean = $term1-&gt;is_parent($term2 [,$relationship])
 Function: return true of $term2 is a parent of $term1
 Returns : boolean
 Args    : second term
 Status  : Public
</pre>
<p>This method returns true if $term2 is a parent of $term1. The operation traverses the tree. The traversal can be limited to the relationship type (&quot;isa&quot; or &quot;partof&quot;) if desired. $term2 can be a bare string, in which case the term names will be used as the basis for term matching (see <b>equals()</b>).</p>
<p>NOTE TO IMPLEMENTORS: Implementing this method will also implement <b>is_descendent()</b>.</p> <h3>match</h3>
<pre> Title   : match
 Usage   : $boolean = $term1-&gt;match($term2)
 Function: return true if $term1 equals $term2 or if $term2 is an &quot;isa&quot; descendent
 Returns : boolean
 Args    : second term
 Status  : Public
</pre>
<p>This method combines <b>equals()</b> and <b>is_descendent()</b> in such a way that the two terms will match if they are the same or if the second term is an instance of the first one. This is also the basis of the operator overloading of eq.</p>
<p>NOTE TO IMPLEMENTORS: This method is defined in terms of other methods and does not need to be implemented.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $term = Bio::Das::FeatureTypeI-&gt;new(@args)
 Function: create a new term
 Returns : new term
 Args    : see below
 Status  : Public
</pre>
<p>This method creates a new Bio::Das::FeatureTypeI. Arguments:</p>

<pre>  Argument    Description
  --------   ------------
  -name       Name of this term
  -accession  Accession number for the term
  -definition Definition of the term
</pre> <h3>add_child</h3>
<pre> Title   : add_child
 Usage   : $boolean = $term-&gt;add_child($term2,$relationship)
 Function: add a child to a term
 Returns : a boolean indicating success
 Args    : new child
 Throws  : a &quot;cycle detected&quot; exception
 Status  : Public
</pre>
<p>This method adds a new child to the indicated node. It may detect a cycle in the DAG and throw a &quot;cycle detected&quot; exception.</p> <h3>delete_child</h3>
<pre> Title   : delete_child
 Usage   : $boolean = $term-&gt;delete_child($term2);
 Function: delete a child of the term
 Returns : a boolean indicating success
 Args    : child to be deleted
 Throws  : a &quot;not a child&quot; exception
 Status  : Public
</pre>
<p>This method deletes a new child from the indicated node. It will throw an exception if the indicated child is not a direct descendent.</p>
