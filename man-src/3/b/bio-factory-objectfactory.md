---
title: "Bio::Factory::ObjectFactory(3)"
name: "bio-factory-objectfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-objectfactory/"
description: "Bio::Factory::ObjectFactory – Instantiates a new Bio::Root::RootI (or derived class) through a factory"
---

<p>Bio::Factory::ObjectFactory – Instantiates a new Bio::Root::RootI (or derived class) through a factory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Factory::ObjectFactory;
    my $factory = Bio::Factory::ObjectFactory-&gt;new(-type =&gt; 'Bio::Ontology::GOterm');
    my $term = $factory-&gt;create_object(-name =&gt; 'peroxisome',
                                       -ontology =&gt; 'Gene Factory',
                                       -identifier =&gt; 'GO:0005777');</code></pre><h2>DESCRIPTION</h2>
<p>This object will build Bio::Root::RootI objects generically.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>CONTRIBUTORS</h2>
<p>This is mostly copy-and-paste with subsequent adaptation from Bio::Seq::SeqFactory by Jason Stajich. Most credits should in fact go to him.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Factory::ObjectFactory-&gt;new();
 Function: Builds a new Bio::Factory::ObjectFactory object 
 Returns : Bio::Factory::ObjectFactory
 Args    : -type      =&gt; string, name of a L&lt;Bio::Root::RootI&gt; derived class.
                         There is no default.
           -interface =&gt; string, name of the interface or class any type
                         specified needs to at least implement.
                         The default is Bio::Root::RootI.
</pre> <h3>create_object</h3>
<pre> Title   : create_object
 Usage   : my $seq = $factory-&gt;create_object(&lt;named parameters&gt;);
 Function: Instantiates a new object of the previously set type.
           This object allows us to genericize the instantiation of
           objects.
           You must have provided -type at instantiation, or have
           called type($mytype) before you can call this method.
 Returns : an object of the type returned by type()
           The return type is configurable using new(-type =&gt;&quot;...&quot;),
           or by calling $self-&gt;type(&quot;My::Fancy::Class&quot;).
 Args    : Initialization parameters specific to the type of
           object we want. Check the POD of the class you set as type.
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $obj-&gt;type($newval)
 Function: Get/set the type of object to be created.
           This may be changed at any time during the lifetime of this
           factory.
 Returns : value of type (a string)
 Args    : newvalue (optional, a string)
</pre> <h3>interface</h3>
<pre> Title   : interface
 Usage   : $obj-&gt;interface($newval)
 Function: Get/set the interface or base class that supplied types
           must at least implement (inherit from).
 Example : 
 Returns : value of interface (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>_validate_type</h3>
<pre> Title   : _validate_type
 Usage   : $factory-&gt;_validate_type($object)
 Function: Called to let derived factories validate the type set
           via type().
           The default implementation here checks whether the supplied
           object skeleton implements the interface set via -interface
           upon factory instantiation.
 Example :
 Returns : TRUE if the type is to be considered valid, and FALSE otherwise.
           Instead of returning FALSE this method may also just throw
           an informative exception.
           The default implementation here will throw an exception
           if the supplied object does not inherit from the interface
           provided by the interface() method.
 Args    : A hash reference blessed into the specified type, allowing
           queries like isa().
</pre>
