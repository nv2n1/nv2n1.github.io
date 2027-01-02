---
title: "Bio::Tools::EUtilities::EUtilDataI(3)"
name: "bio-tools-eutilities-eutildatai"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-eutildatai/"
description: "Bio::Tools::EUtilities::EUtilDataI – EUtil data object interface."
---

<p>Bio::Tools::EUtilities::EUtilDataI – EUtil data object interface.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  # say you had some data in a hash ref ($data) and wanted to create hierarchies
  # of object using the same interface, starting with the topmost...
  # $object is a Bio::Tools::EUtilities::EUtilDataI instance
  $object-&gt;_add_data($data);
  # in _add_data()... sort through keys and create subobjects as needed
  if ($key eq 'foo') {
     my $sub = Bio::Tools::EUtilities::FooData-&gt;new(-eutil =&gt; 'efoo',
                                                    -type =&gt; 'foo');
     $sub-&gt;_add_data($subdata);
     # store into parent object as needed...
     ...
   }
   # access stored data
   while (my $sub = $parent-&gt;next_Foo) {...}</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple interface which allows creation of simple typed object hierarchies. Single layers can be accessed via simple iterators (next_* methods) or retrieved all at once (get_*) methods; nested data can be iterated through nested iterators for each object, or retrieved using get_all_* methods.</p>
<p>This interface defines common methods required for all eutil data-holding objects: <b>_add_data()</b>, <b>eutil()</b>, and <b>type()</b>. It also specifies inheriting interface classes use at least one of three methods: <b>get_ids()</b>, <b>get_term()</b>, or <b>get_database()</b>, which are the three types of data that eutils mainly centers on.</p>
<p>Generally, <b>eutil()</b> is the Bio::Tools::EUtilities parser used to set the data. Similarly, <b>datatype()</b> is the specific data type for the class.</p>
<p>Implementations which rely on subclasses to store data and have iterators should also define a generalized <b>rewind()</b> method that (by default) rewinds all iterators to the start. Args passed can specify exactly which iterator to rewind and (if possible) recursively rewind nested object iterators.</p>
<p>As the method implies, <b>_add_data()</b> is a private method that adds data chunks to the object and sets internal parameters for the various data objects. Methods corresponding to the data type simply return the set data or iterate through the data sets if the values are more complex. Data can alternatively be passed through the object constructor.</p> <h3>eutil</h3>
<pre> Title    : eutil
 Usage    : $eutil-&gt;$foo-&gt;eutil
 Function : Get/Set eutil
 Returns  : string
 Args     : string (eutil)
 Throws   : on invalid eutil
</pre> <h3>datatype</h3>
<pre> Title   : type
 Usage   : $type = $qd-&gt;datatype;
 Function: retrieve simple data type object holds (linkset, docsum, item, etc)
 Returns : string (eutil name)
 Args    : none
 Note    : this is probably more useful for devs than for users as a way to keep
           track of the various types of modules used
</pre> <h3>rewind</h3>
<pre> Title    : rewind
 Usage    : $esum-&gt;rewind
 Function : rewinds the requested iterator
 Returns  : none
 Args     : [OPTIONAL] may include 'all', 'recursive', etc.
</pre> <h3>_add_data</h3>
<pre> Title    : _add_data
 Usage    : $foo-&gt;_add_data($data)
 Function : adds data to current object as a chunk
 Returns  : none
 Args     : hash ref containing relevant data
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting
 Note     : Used generally for debugging and for the print_* methods
</pre> <h3>_text_wrap</h3>
<pre> Title    : _text_wrap
 Usage    : $foo-&gt;_text_wrap($string)
 Function : private internal wrapper for Text::Wrap::wrap
 Returns  : string
 Args     : string
 Note     : Internal use only.  Simple wrapper method.
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields &lt;cjfields@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2006-2013 by Chris Fields.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
