---
title: "Bio::Search::Result::ResultFactory(3)"
name: "bio-search-result-resultfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-resultfactory/"
description: "Bio::Search::Result::ResultFactory – A factory to create Bio::Search::Result::ResultI objects"
---

<p>Bio::Search::Result::ResultFactory – A factory to create Bio::Search::Result::ResultI objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::Result::ResultFactory;
    my $factory = Bio::Search::Result::ResultFactory-&gt;new();
    my $resultobj = $factory-&gt;create(@args);</code></pre><h2>DESCRIPTION</h2>
<p>This is a general way of hiding the object creation process so that we can dynamically change the objects that are created by the SearchIO parser depending on what format report we are parsing.</p>
<p>This object is for creating new Results.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Result::ResultFactory-&gt;new();
 Function: Builds a new Bio::Search::Result::ResultFactory object 
 Returns : Bio::Search::Result::ResultFactory
 Args    :
</pre> <h3>create</h3>
<pre> Title   : create
 Usage   : $factory-&gt;create(%args)
 Function: Create a new L&lt;Bio::Search::Result::ResultI&gt; object  
 Returns : L&lt;Bio::Search::Result::ResultI&gt;
 Args    : hash of initialization parameters
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $factory-&gt;type('Bio::Search::Result::GenericResult');
 Function: Get/Set the Result creation type
 Returns : string
 Args    : [optional] string to set
</pre>
