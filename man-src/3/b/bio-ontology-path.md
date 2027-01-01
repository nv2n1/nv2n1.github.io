---
title: "Bio::Ontology::Path(3)"
name: "bio-ontology-path"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-path/"
description: "Bio::Ontology::Path – a path for an ontology term graph"
---

<p>Bio::Ontology::Path – a path for an ontology term graph</p> <h2>SYNOPSIS</h2>
<pre><code>  $path = Bio::Ontology::Path-&gt;new( -identifier     =&gt; "16847",
                                    -subject_term   =&gt; $subj,
                                    -object_term    =&gt; $obj,
                                    -predicate_term =&gt; $pred,
                                    -distance       =&gt; 3 );</code></pre><h2>DESCRIPTION</h2>
<p>This is a basic implementation of Bio::Ontology::PathI.</p>
<p>Essiantially this is a very thin extension of Bio::Ontology::Relationship. It basically adds a method <b>distance()</b>.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<pre> Hilmar Lapp &lt;hlapp@gmx.net&gt;
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $rel = Bio::Ontology::Path-&gt;new(-identifier   =&gt; &quot;16847&quot;,
                                           -subject_term =&gt; $subject,
                                           -object_term  =&gt; $object,
                                           -predicate_term =&gt; $type );
                                           -distance     =&gt; 3 );
 Function: Creates a new Bio::Ontology::Path.
 Returns : A new Bio::Ontology::Path object.
 Args    : -identifier     =&gt; the identifier of this relationship [scalar]
           -subject_term   =&gt; the subject term [Bio::Ontology::TermI]
           -object_term    =&gt; the object term [Bio::Ontology::TermI]  
           -predicate_term =&gt; the predicate term [Bio::Ontology::TermI]
           -distance       =&gt; the distance between subject and object
</pre> <h3>init</h3>
<pre> Title   : init()
 Usage   : $rel-&gt;init();   
 Function: Initializes this Path to all undef.
 Returns : 
 Args    :
</pre> <h3>distance</h3>
<pre> Title   : distance
 Usage   : $obj-&gt;distance($newval)
 Function: Get/set the distance between the two terms connected
           by this path.
           Note that modifying the distance may not be meaningful. The
           implementation here is not connected to any graph engine,
           so changing an existing value may simply render the
           attribute's value wrong.
 Example : 
 Returns : value of distance (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>to_string</h3>
<pre> Title   : to_string()
 Usage   : print $rel-&gt;to_string();
 Function: to_string method for Path.
 Returns : A string representation of this Path.
 Args    :
</pre>
