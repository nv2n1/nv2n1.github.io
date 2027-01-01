---
title: "Bio::Factory::ObjectFactoryI(3)"
name: "bio-factory-objectfactoryi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-objectfactoryi/"
description: "Bio::Factory::ObjectFactoryI – A General object creator factory"
---

<p>Bio::Factory::ObjectFactoryI – A General object creator factory</p> <h2>SYNOPSIS</h2>
<p># see the implementations of this interface for details but # basically</p><pre><code>    my $obj = $factory-&gt;create(%args);</code></pre><h2>DESCRIPTION</h2>
<p>This interface is the basic structure for a factory which creates new objects. In this case it is up to the implementer to check arguments and initialize whatever new object the implementing class is designed for.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>create</h3>
<pre> Title   : create
 Usage   : $factory-&gt;create(%args)
 Function: Create a new object  
 Returns : a new object
 Args    : hash of initialization parameters
</pre> <h3>create_object</h3>
<pre> Title   : create_object
 Usage   : $obj = $factory-&gt;create_object(%args)
 Function: Create a new object.
           This is supposed to supersede create(). Right now it only delegates
           to create().
 Returns : a new object
 Args    : hash of initialization parameters
</pre>
