---
title: "Bio::SearchIO::EventHandlerI(3)"
name: "bio-searchio-eventhandleri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-eventhandleri/"
description: "Bio::SearchIO::EventHandlerI – An abstract Event Handler for Search Result parsing"
---

<p>Bio::SearchIO::EventHandlerI – An abstract Event Handler for Search Result parsing</p> <h2>SYNOPSIS</h2>
<p># do not use this object directly it is an interface # See Bio::SearchIO::SearchResultEventBuilder for an implementation</p><pre><code>    use Bio::SearchIO::SearchResultEventBuilder;
    my $handler = Bio::SearchIO::SearchResultEventBuilder-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes the basic methods needed to handle Events thrown from parsing a Search Result such as FASTA, BLAST, or HMMer.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>start_result</h3>
<pre> Title   : start_result
 Usage   : $handler-&gt;start_result($data)
 Function: Begins a result event cycle
 Returns : none 
 Args    : Type of Result
</pre> <h3>end_result</h3>
<pre> Title   : end_result
 Usage   : $handler-&gt;end_result($data)
 Function: Ends a result event cycle
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>start_hsp</h3>
<pre> Title   : start_hsp
 Usage   : $handler-&gt;start_hsp($data)
 Function: Start a HSP event cycle
 Returns : none
 Args    : type of element
           associated hashref
</pre> <h3>end_hsp</h3>
<pre> Title   : end_hsp
 Usage   : $handler-&gt;end_hsp()
 Function: Ends a HSP event cycle
 Returns : Bio::Search::HSP::HSPI object
 Args    : type of event and associated hashref
</pre> <h3>start_hit</h3>
<pre> Title   : start_hit
 Usage   : $handler-&gt;start_hit()
 Function: Starts a Hit event cycle
 Returns : none
 Args    : type of event and associated hashref
</pre> <h3>end_hit</h3>
<pre> Title   : end_hit
 Usage   : $handler-&gt;end_hit()
 Function: Ends a Hit event cycle
 Returns : Bio::Search::Hit::HitI object
 Args    : type of event and associated hashref
</pre> <h3>start_iteration</h3>
<pre> Title   : start_iteration
 Usage   : $handler-&gt;start_iteration()
 Function: Starts an Iteration event cycle
 Returns : none
 Args    : type of event and associated hashref
</pre> <h3>end_iteration</h3>
<pre> Title   : end_iteration
 Usage   : $handler-&gt;end_iteration()
 Function: Ends an Iterationevent cycle
 Returns : Bio::Search::Iteration::IterationI object
 Args    : type of event and associated hashref
</pre> <h3>register_factory</h3>
<pre> Title   : register_factory
 Usage   : $handler-&gt;register_factory('TYPE',$factory);
 Function: Register a specific factory for a object type class
 Returns : none
 Args    : string representing the class and
           Bio::Factory::ObjectFactoryI
</pre>
<p>See Bio::Factory::ObjectFactoryI for more information</p> <h3>factory</h3>
<pre> Title   : factory
 Usage   : my $f = $handler-&gt;factory('TYPE');
 Function: Retrieves the associated factory for requested 'TYPE'
 Returns : a Bio::Factory::ObjectFactoryI
 Throws  : Bio::Root::BadParameter if none registered for the supplied type
 Args    : name of factory class to retrieve
</pre>
<p>See Bio::Factory::ObjectFactoryI for more information</p> <h3>Bio::Event::EventHandlerI methods</h3> <h3>will_handle</h3>
<pre> Title   : will_handle
 Usage   : if( $handler-&gt;will_handle($event_type) ) { ... }
 Function: Tests if this event builder knows how to process a specific event
 Returns : boolean
 Args    : event type name
</pre> <h3>SAX methods</h3>
<p>See Bio::Event::EventHandlerI for the additional SAX methods.</p>
