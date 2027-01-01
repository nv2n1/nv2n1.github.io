---
title: "Bio::Search::HSP::HSPFactory(3)"
name: "bio-search-hsp-hspfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-hspfactory/"
description: "Bio::Search::HSP::HSPFactory – A factory to create Bio::Search::HSP::HSPI objects"
---

<p>Bio::Search::HSP::HSPFactory – A factory to create Bio::Search::HSP::HSPI objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::HSP::HSPFactory;
    my $factory = Bio::Search::HSP::HSPFactory-&gt;new();
    my $resultobj = $factory-&gt;create(@args);</code></pre><h2>DESCRIPTION</h2>
<p>This is a general way of hiding the object creation process so that we can dynamically change the objects that are created by the SearchIO parser depending on what format report we are parsing.</p>
<p>This object is for creating new HSPs.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::HSPFactory-&gt;new();
 Function: Builds a new Bio::Search::HSP::HSPFactory object 
 Returns : Bio::Search::HSP::HSPFactory
 Args    :
</pre> <h3>create</h3>
<pre> Title   : create
 Usage   : $factory-&gt;create(%args)
 Function: Create a new L&lt;Bio::Search::HSP::HSPI&gt; object  
 Returns : L&lt;Bio::Search::HSP::HSPI&gt;
 Args    : hash of initialization parameters
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $factory-&gt;type('Bio::Search::HSP::GenericHSP');
 Function: Get/Set the HSP creation type
 Returns : string
 Args    : [optional] string to set
</pre>
