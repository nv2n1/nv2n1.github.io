---
title: "Bio::SeqIO::game::gameSubs(3)"
name: "bio-seqio-game-gamesubs"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-game-gamesubs/"
description: "Bio::SeqIO::game::gameSubs – a base class for game-XML parsing"
---

<p>Bio::SeqIO::game::gameSubs -- a base class for game-XML parsing</p> <h2>SYNOPSIS</h2>
<pre><code>Not used directly</code></pre><h2>DESCRIPTION</h2>
<p>A bag of tricks for game-XML parsing. The PerlSAX handler methods were stolen from Chris Mungall's XML base class, which he stole from Ken MacLeod's XML::Handler::Subs</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sheldon McKay</h2>
<p>Email mckays@cshl.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : not used directly
 Returns : a gameHandler object
 Args    : an XML filename
</pre> <h3>go</h3>
<pre> Title   : go
 Usage   : not used directly
 Function: starts PerlSAX XML parsing
</pre> <h3>start_document</h3>
<pre> Title   : start_document
 Usage   : not used directly
</pre> <h3>end_document</h3>
<pre> Title   : end_document
 Usage   : not used directly
</pre> <h3>start_element</h3>
<pre> Title   : start_element
 Usage   : not used directly
</pre> <h3>end_element</h3>
<pre> Title   : end_element
 Usage   : not used directly
</pre> <h3>characters</h3>
<pre> Title   : characters
 Usage   : not used directly
</pre> <h3>strip_characters</h3>
<pre> Title   : strip_characters
 Usage   : not used directly
 Function: cleans up XML element contents
</pre> <h3>curr_element</h3>
<pre> Title   : curr_element
 Usage   : not used directly
 Function: returns the currently open element
</pre> <h3>flush</h3>
<pre> Title   : flush
 Usage   : $self-&gt;flush($element) # or $element-&gt;flush
 Function: prune a branch from the XML tree
 Returns : true if successful
 Args    : an element object (optional)
</pre> <h3>complain</h3>
<pre> Title   : complain
 Usage   : $self-&gt;complain(&quot;This is terrible; I am not happy&quot;)
 Function: throw a non-fatal warning, formats message for pretty-printing
 Returns : nothing
 Args    : a list of strings
</pre> <h3>dbxref</h3>
<pre> Title   : dbxref
 Usage   : $self-&gt;db_xref($el, $tags) 
 Function: an internal method to flatten dbxref elements
 Returns : the db_xref (eg wormbase:C02D5.1)
 Args    : an element object (reqd) and a hash ref of tag/values (optional)
</pre> <h3>comment</h3>
<pre> Title   : comment
 Usage   : $self-&gt;comment($comment_element)
 Function: a method to flatten comment elements
 Returns : a string
 Args    : an comment element (reqd) and a hash ref of tag/values (optional)
 Note    : The hope here is that we can unflatten structured comments
           in game-derived annotations happen to make a return trip
</pre> <h3>property</h3>
<pre> Title   : property
 Usage   : $self-&gt;property($property_element)
 Function: an internal method to flatten property elements
 Returns : a hash reference
 Args    : an property/output element (reqd) and a hash ref of tag/values (optional)
 Note: This method is aliased to 'output' to handle structurally identical output elements
</pre> <h3>evidence</h3>
<pre> Title   : evidence
 Usage   : $self-&gt;evidence($evidence_element)
 Function: a method to flatten evidence elements
 Returns : a string
 Args    : an evidence element
</pre> <h3>date</h3>
<pre> Title   : date
 Usage   : $self-&gt;date($date_element)
 Function: a method to flatten date elements
 Returns : true if successful
 Args    : a date element
</pre> <h3>protein_id</h3>
<pre> Title   : protein_id
 Usage   : $pid = $self-&gt;protein_id($cds, $standard_name)
 Function: a method to search for a protein name
 Returns : a string
 Args    : the CDS object plus the transcript\'s 'standard_name'
</pre>
