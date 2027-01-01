---
title: "Bio::OntologyIO::Handlers::BaseSAXHandler(3)"
name: "bio-ontologyio-handlers-basesaxhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontologyio-handlers-basesaxhandler/"
description: "Bio::OntologyIO::Handlers::BaseSAXHandler – base class for SAX Handlers"
---

<p>Bio::OntologyIO::Handlers::BaseSAXHandler – base class for SAX Handlers</p> <h2>SYNOPSIS</h2>
<pre><code>See description.</code></pre><h2>DESCRIPTION</h2>
<p>This module is an abstract module, serving as the base of any SAX Handler implementation. It tries to offer the framework that SAX handlers generally need, such as tag_stack, char_store, etc.</p>
<p>In the implementation handler, you can take advantage of this based module by the following suggestions.</p>
<p>1) In start_element,</p>

<pre> sub start_element {
     my $self=shift;
     my $tag=$_[0]-&gt;{Name};
     my %args=%{$_[0]-&gt;{Attributes}};
     # Your code here.
     # Before you conclude the method, write these 2 line.
     $self-&gt;_visited_count_inc($tag);
     $self-&gt;_push_tag($tag);
 }
</pre>
<p>2) In end_element,</p>

<pre> sub end_element {
     my $self=shift;
     my $tag=shift-&gt;{Name};
     # Your code here.
     # Before you conclude the method, write these 2 lines.
     $self-&gt;_visited_count_dec($tag);
     $self-&gt;_pop_tag;
 }
</pre>
<p>3) In characters, or any other methods where you may use the tag stack or count</p>

<pre> sub characters {
     my $self=shift;
     my $text=shift-&gt;{Data};
     $self-&gt;_chars_hash-&gt;{$self-&gt;_top_tag} .= $text;
 }
 $count = $self-&gt;_visited_count('myTag');
 $tag = $self-&gt;_top_tag;
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Juguang Xiao, juguang@tll.org.sg</p> <h3>APPENDIX</h3>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_tag_stack</h3>
<pre>  Title   : _tag_stack
  Usage   : @tags = $self-&gt;_tag_stack;
  Function: Get an array of tags that have been accessed but not enclosed.
  Return  :
  Args    :
</pre> <h3>_push_tag</h3> <h3>_pop_tag</h3> <h3>_top_tag</h3>
<pre>  Title   : _top_tag
  Usage   : $top = $self-&gt;_top_tag;
  Function: get the top tag in the tag stack.
  Return  : a tag name
  Args    : [none]
</pre> <h3>_chars_hash</h3>
<pre>  Title   : _chars_hash
  Usage   : $hash= $self-&gt;_chars_hash;
  Function: return the character cache for the specific tag
  Return  : a hash reference, which is intent for character storage for tags
  Args    : [none]
</pre> <h3>_current_hash</h3> <h3>_visited_count_inc</h3>
<pre>  Title   : _vistied_count_inc
  Usage   : $self-&gt;vistied_count_inc($tag); # the counter for the tag increase
  Function: the counter for the tag increase
  Return  : the current count after this increment
  Args    : the tag name [scalar]
</pre> <h3>_visited_count_dec</h3>
<pre>  Title   : _visited_count_dec
  Usage   : $self-&gt;_visited_count_dec($tag);
  Function: the counter for the tag decreases by one
  Return  : the current count for the specific tag after the decrement
  Args    : the tag name [scalar]
</pre> <h3>_visited_count</h3>
<pre>  Title   : _visited_count
  Usage   : $count = $self-&gt;_visited_count
  Function: return the counter for the tag
  Return  : the current counter for the specific tag
  Args    : the tag name [scalar]
</pre>
