---
title: "Bio::Biblio::BiblioBase(3)"
name: "bio-biblio-bibliobase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-biblio-bibliobase/"
description: "Bio::Biblio::BiblioBase – an abstract base for other biblio classes"
---

<p>Bio::Biblio::BiblioBase – an abstract base for other biblio classes</p> <h2>VERSION</h2>
<p>version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code> # do not instantiate this class directly</code></pre><h2>DESCRIPTION</h2>
<p>It is a base class where all other biblio data storage classes inherit from. It does not reflect any real-world object, it exists only for convenience, in order to have a place for shared code.</p> <h3>Accessors</h3>
<p>All attribute names can be used as method names. When used without any parameter the method returns current value of the attribute (or undef), when used with a value the method sets the attribute to this value and also returns it back. The set method also checks if the type of the new value is correct.</p> <h3>Custom classes</h3>
<p>If there is a need for new attributes, create your own class which usually inherits from <i>Bio::Biblio::Ref</i>. For new types of providers and journals, let your class inherit directly from this <i>Bio::Biblio::BiblioBase</i> class.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The <i></i><b><i>new()</i></b><i></i> class method constructs a new biblio storage object. It accepts list of named arguments - the same names as attribute names prefixed with a minus sign. Available attribute names are listed in the documentation of the individual biblio storage objects.</p> <h2>INTERNAL METHODS</h2> <h3>_accessible</h3>
<p>This method should not be called here; it should be implemented by a subclass</p> <h3>_attr_type</h3>
<p>This method should not be called here; it should be implemented by a subclass</p> <h3>AUTOLOAD</h3>
<p>Deal with 'set_' and 'get_' methods</p> <h3>_wrong_type_msg</h3>
<p>Set methods test whether incoming value is of a correct type; here we return message explaining it</p> <h3>print_me</h3>
<p>Probably just for debugging TBD: to decide...</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://redmine.open-bio.org/projects/bioperl/
</pre> <h2>LEGAL</h2> <h3>Authors</h3>
<p>Martin Senger &lt;senger@ebi.ac.uk&gt;</p> <h3>Copyright and License</h3>
<p>This software is Copyright (c) by 2002 European Bioinformatics Institute and released under the license of the same terms as the perl 5 programming language system itself</p>
