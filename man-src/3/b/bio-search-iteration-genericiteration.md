---
title: "Bio::Search::Iteration::GenericIteration(3)"
name: "bio-search-iteration-genericiteration"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-iteration-genericiteration/"
description: "Bio::Search::Iteration::GenericIteration – A generic implementation of the Bio::Search::Iteration::IterationI interface."
---

<p>Bio::Search::Iteration::GenericIteration – A generic implementation of the Bio::Search::Iteration::IterationI interface.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::Iteration::GenericIteration;
    my $it = Bio::Search::GenericIteration-&gt;new(
                              -number =&gt; 1,
                              -converged =&gt; 0,
                              -newhits_unclassified =&gt; [@newhits_unclass],
                              -newhits_below =&gt; [@newhits_below_threshold],
                              -newhits_not_below =&gt; [@newhits_not_below_threshold],
                              -oldhits_below =&gt; [@oldhits_below_threshold],
                              -oldhits_newly_below =&gt; [@oldhits_newly_below_threshold],
                              -oldhits_not_below =&gt; [@oldhits_not_below_threshold],
                                        );</code></pre><p># TODO: Describe how to configure a SearchIO stream so that it generates # GenericIteration objects.</p><h2>DESCRIPTION</h2>
<p>This module acts as a container for Bio::Search::Hit::HitI objects, allowing a Search::Result::ResultI object to partition its hits based on which iteration the hit occurred in (e.g., a PSI-BLAST round).</p>
<p>Unless you're writing a parser, you won't ever need to create a GenericIteration or any other IterationI-implementing object. If you use the SearchIO system, IterationI objects are created automatically from a SearchIO stream which returns Bio::Search::Result::ResultI objects and you get the IterationI objects via the ResultI API.</p>
<p>For documentation on what you can do with GenericIteration (and other IterationI objects), please see the API documentation in Bio::Search::Iteration::IterationI.</p>
<p>Bio::Search::Iteration::GenericIteration is similar in spirit to the deprecated Bio::Tools::BPlite::Iteration modules in bioperl releases prior to 1.6, except that Bio::Search::Iteration::GenericIteration is a pure container, without any parsing functionality as is in Bio::Tools::BPlite::Iteration.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Steve Chervitz</h2>
<p>Email sac@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Iteration-&gt;new(%args);
 Function: Builds a new Bio::Search::Iteration object 
 Returns : Bio::Search::Iteration::GenericIteration object
 Args    : -number =&gt; integer for the number of this iteration (required)
           -converged =&gt; boolean value whether or not the iteration converged
           -newhits_unclassified =&gt; array reference to hits that were not found
                       in a previous iteration for the iteration and have not been 
                       classified with regard to the inclusion threshold
           # The following are only used for PSI-BLAST reports:
           -newhits_below =&gt; array reference to hits were not found in a 
                        previous iteration and are below the inclusion threshold.
           -newhits_not_below =&gt; array reference to hits that were not found in a 
                        previous iteration below threshold that and are not below 
                        the inclusion threshold threshold.
           -oldhits_below =&gt; array reference to hits that were found
                        in a previous iteration below inclusion threshold and are
                        still below threshold in the current iteration.
           -oldhits_newly_below =&gt; array reference to hits that were found
                        in a previous iteration above threshold but are below
                        threshold in the current iteration.
           -oldhits_not_below =&gt; array reference to hits that were found in a
                        previous iteration above threshold that and are still above
                        the inclusion threshold threshold.
           -hit_factory =&gt; Bio::Factory::ObjectFactoryI capable of making
                        Bio::Search::Hit::HitI objects
</pre> <h3>number</h3>
<p>See documentation in Bio::Search::Iteration::IterationI.</p> <h3>converged</h3>
<p>See documentation in Bio::Search::Iteration::IterationI.</p> <h3>hit_factory</h3>
<pre> Title   : hit_factory
 Usage   : $hit-&gt;hit_factory($hit_factory)
 Function: Get/set the factory used to build HitI objects if necessary.
 Returns : Bio::Factory::ObjectFactoryI
 Args    : Bio::Factory::ObjectFactoryI
</pre> <h3>next_hit</h3>
<p>This iterates through all old hits as returned by oldhits followed by all new hits as returned by newhits.</p>
<p>For more documentation see <b>Bio::Search::Iteration::IterationI::next_hit()</b>.</p> <h3>next_hit_new</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::next_hit_new()</b>.</p> <h3>next_hit_old</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::next_hit_old()</b>.</p> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $iteration-&gt;rewind;
 Function: Allow one to reset the Hit iterators to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
</pre> <h3>num_hits</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::num_hits()</b>.</p> <h3>num_hits_new</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::num_hits_new()</b>.</p> <h3>num_hits_old</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::num_hits_old()</b>.</p> <h3>add_hit</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::add_hit()</b>.</p> <h3>hits</h3>
<p>See Documentation in InterfaceI.</p> <h3>newhits</h3>
<p>Returns a list containing all newhits in this order:</p>
<p>newhits_below_threshold newhits_not_below_threshold newhits_unclassified</p>
<p>See more documentation in InterfaceI.</p> <h3>newhits_below_threshold</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::newhits_below_threshold()</b>.</p> <h3>newhits_not_below_threshold</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::newhits_not_below_threshold()</b>.</p> <h3>newhits_unclassified</h3>
<pre> Title   : newhits_unclassified
 Usage   : foreach( $iteration-&gt;hits_unclassified ) {...}
 Function: Gets all newhits that have not been partitioned into
           sets relative to the inclusion threshold.
 Returns : Array of Bio::Search::Hit::HitI objects.
 Args    : none
</pre> <h3>oldhits</h3>
<p>Returns a list containing all oldhits in this order:</p>
<p>oldhits_below_threshold oldhits_newly_below_threshold oldhits_not_below_threshold</p>
<p>See more documentation in InterfaceI.</p> <h3>oldhits_below_threshold</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::oldhits_below_threshold()</b>.</p> <h3>oldhits_newly_below_threshold</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::oldhits_newly_below_threshold()</b>.</p> <h3>oldhits_not_below_threshold</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::oldhits_not_below_threshold()</b>.</p> <h3>hits_below_threshold</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::hits_below_threshold()</b>.</p> <h3>get_hit</h3>
<p>See documentation in <b>Bio::Search::Iteration::IterationI::get_hit()</b>.</p>
<p>To free up the memory used by the <b>get_hit()</b> functionality, call <b>free_hit_lookup()</b>.</p>
<p>This functionality might be useful at the Result level, too. <b>BlastResult::get_hit()</b> would return a list of HitI objects for hits that occur in multiple iterations.</p> <h3>free_hit_lookup</h3>
<pre> Purpose : Frees up the memory used by the get_hit() functionality.
           For the memory-conscious.
</pre>
