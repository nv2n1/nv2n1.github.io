---
title: "Bio::Search::Iteration::IterationI(3)"
name: "bio-search-iteration-iterationi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-iteration-iterationi/"
description: "Bio::Search::Iteration::IterationI – Abstract interface to an iteration from an iterated search result, such as PSI-BLAST."
---

<p>Bio::Search::Iteration::IterationI – Abstract interface to an iteration from an iterated search result, such as PSI-BLAST.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Bio::Search::Iteration::IterationI objects cannot be 
    # instantiated since this module defines a pure interface.
    # Given an object that implements the 
    # Bio::Search::Iteration::IterationI interface, 
    # you can do the following things with it:
    # First, open up a SearchIO stream
    use Bio::SearchIO;
    my $file = shift or die "Usage: $0 &lt;BLAST-report-file&gt;\n";
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'blast',
                               -file =&gt; $file # comment out this line to read STDIN
                              );
    # Iterate over all results in the input stream
    while (my $result = $in-&gt;next_result) {
        printf "Result #%d: %s\n", $in-&gt;result_count, $result-&gt;to_string;
        printf "Total Iterations: %d\n", $result-&gt;num_iterations();
        # Iterate over all iterations and process old and new hits
        # separately.
        while( my $it = $result-&gt;next_iteration) { 
            printf "\nIteration %d\n", $it-&gt;number;
            printf "Converged: %d\n", $it-&gt;converged;
            # Print out the hits not found in previous iteration
            printf "New hits: %d\n", $it-&gt;num_hits_new;
            while( my $hit = $it-&gt;next_hit_new ) {
                printf "  %s, Expect=%g\n", $hit-&gt;name, $hit-&gt;expect; 
            }
            # Print out the hits found in previous iteration
            printf "Old hits: %d\n", $it-&gt;num_hits_old; 
            while( my $hit = $it-&gt;next_hit_old ) {
                printf "  %s, Expect=%g\n", $hit-&gt;name, $hit-&gt;expect; 
            }
        }
        printf "%s\n\n", '-' x 50;
    }
    printf "Total Reports processed: %d: %s\n", $in-&gt;result_count;
    __END__
    # NOTE: The following functionality is just proposed
    # (does not yet exist but might, given sufficient hew and cry):
    # Zero-in on the new hits found in last iteration.
    # By default, iteration() returns the last one.
    my $last_iteration = $result-&gt;iteration();
    while( my $hit = $last_iteration-&gt;next_hit) {
        # Do something with new hit...
    }
    # Get the first iteration
    my $first_iteration = $result-&gt;iteration(1);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Search::Result::ResultI objects are data structures containing the results from the execution of a search algorithm. As such, it may contain various algorithm specific information as well as details of the execution, but will contain a few fundamental elements, including the ability to return Bio::Search::Hit::HitI objects.</p> <h3>Classification of Hits</h3>
<p>Within a given iteration, the hits can be classified into a number of useful subsets based on whether or not the hit appeard in a previous iteration and whether or not the hit is below the threshold E-value for inclusion in the score matrix model.</p>

<pre>                           All hits
                             (A)
               _______________|_________________
               |                               |
            New hits                        Old hits
              (B)                             (C)
      _________|________                _______|_________
      |                |                |               |
    Below            Above             Below          Above
  threshold        threshold         threshold      threshold
     (D)              (E)              (F)             (G)
                               _________|___________
                               |                   |
                         Occurred in a         Occurred in a
                         previous iteration    previous iteration
                         below threshold       above threshold
                              (H)                  (I)
</pre>
<p>Notes: The term <i>threshold</i> in the diagram and descriptions below refer to this inclusion threshold. <i>Below threshold</i> actually means <i>at or below threshold</i>.</p>
<p>The IterationI interface defines a number of methods for extracting these subsets of hits.</p>
<ul> <li><b>newhits_below_threshold()</b> [subset D] <p>Hits that did not appear in a previous iteration and are below threshold in the current iteration.</p> </li> <li><b>newhits_not_below_threshold()</b> [subset E] <p>Hits that did not appear in a previous iteration and are not below threshold in the current iteration.</p> </li> <li><b>newhits()</b> [subset B] <p>All newly found hits, below and above the inclusion threshold. This is the union of <b>newhits_below_threshold()</b> + <b>newhits_not_below_threshold()</b> [subset D + subset E].</p> </li> <li><b>oldhits_below_threshold()</b> [subset H] <p>Hits that appeared in a previous iteration below threshold and are still below threshold in the current iteration.</p> </li> <li><b>oldhits_newly_below_threshold()</b> [subset I] <p>Hits that appeared in a previous iteration above threshold but are below threshold in the current iteration. (Not applicable to the first iteration.)</p> </li> <li><b>oldhits_not_below_threshold()</b> [subset G] <p>Hits that appeared in a previous iteration not below threshold and are still not below threshold in the current iteration.</p> </li> <li><b>oldhits()</b> [subset C] <p>All hits that occurred in a previous iteration, whether below or above threshold in the current iteration. Union of <b>oldhits_below_threshold()</b> + <b>oldhits_newly_below_threshold()</b> + <b>oldhits_not_below_threshold()</b> [subset H + subset I + subset G]. (Not applicable to the first iteration.)</p> </li> <li><b>hits_below_threshold()</b> [subset D + subset F] <p>All hits, old and new, that are below the inclusion threshold in this iteration. This is the union of <b>newhits_below_threshold()</b> + <b>oldhits_below_threshold()</b> + <b>oldhits_newly_below_threshold()</b> [subset D + subset H + subset I].</p> </li> <li><b>hits()</b> [subset A] <p>The union of <b>newhits()</b> and <b>oldhits()</b> [subset B + subset C].</p> </li>
</ul>
<p>For the first iteration, the methods oldhits, oldhits_below_threshold, oldhits_newly_below_threshold, and <b>oldhits_not_below_threshold()</b> will return empty lists.</p>
<p>Iterator and numbers-of-hit methods are provided for subsets A, B, and C:</p>
<ul> <li><b>next_hit_new()</b>, <b>num_hits_new()</b> [subset B]</li> <li><b>next_hit_old()</b>, <b>num_hits_old()</b> [subset C]</li> <li><b>next_hit()</b>, <b>num_hits()</b> [subset A]</li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Steve Chervitz &lt;sac@bioperl.org&gt;</p>
<p>See the FEEDBACK section for where to send bug reports and comments.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Steve Chervitz. All Rights Reserved.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>number</h3>
<pre> Title   : number
 Usage   : $it_number = $iteration-&gt;number();
 Purpose : returns the number of the iteration (a.k.a &quot;round&quot;) 
           within the Result.
 Returns : integer
 Args    : [optional] integer to set the number of the iteration
</pre> <h3>converged</h3>
<pre> Title   : converged
 Usage   : $it_converged = $iteration-&gt;converged();
 Purpose : Indicates whether or not the iteration has converged 
 Returns : boolean 
 Args    : [optional] boolean value to set the converged of the iteration
</pre> <h3>next_hit</h3>
<pre> Title   : next_hit
 Usage   : while( $hit = $iteration-&gt;next_hit( [$found_again]) ) { ... }
 Purpose : Iterates through all of the HitI objects
           including new hits and old hits found in a previous iteration
           and both below and above the inclusion threshold.
           Corresponds to subset A in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : A Bio::Search::Hit::HitI object or undef if there are no more.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: hits, &quot;Classification of Hits&quot;</p>
<p><b>next_hit()</b> iterates through all hits, including the new ones for this iteration and those found in previous iterations. You can interrogate each hit using Bio::Search::Hit::HitI::found_again to determine whether it is new or old.</p>
<p>To get just the new hits, use next_hit_new. To get just the old hits, use next_hit_old.</p> <h3>next_hit_new</h3>
<pre> Title   : next_hit_new
 Usage   : while( $hit = $iteration-&gt;next_hit_new() ) { ... }
 Purpose : Iterates through all newly found hits (did not occur in a
           previous iteration) and are either below or above the inclusion threshold.
           Corresponds to subset B in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : A Bio::Search::Hit::HitI object or undef if there are no more.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: next_hit, next_hit_old, newhits, &quot;Classification of Hits&quot;</p> <h3>next_hit_old</h3>
<pre> Title   : next_hit_old
 Usage   : while( $hit = $iteration-&gt;next_hit_old() ) { ... }
 Purpose : Iterates through the Hit objects representing just the
           hits that have been found in a previous iteration, whether
           below or above the inclusion threshold.
           Corresponds to subset C in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : A Bio::Search::Hit::HitI object or undef if there are no more.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: next_hit, next_hit_old, oldhits, &quot;Classification of Hits&quot;</p> <h3>num_hits</h3>
<pre> Title   : num_hits
 Usage   : my $hitcount_total = $iteration-&gt;num_hits
 Purpose : Returns the total number of hits for this query result, including new and old
           below and above inclusion threshold.
 Returns : integer
 Args    : none
</pre>
<p>See Also: num_hits_new, num_hits_old, &quot;Classification of Hits&quot;</p> <h3>num_hits_new</h3>
<pre> Title   : num_hits_new
 Usage   : my $hitcount_new = $result-&gt;num_hits_new;
         : my $hitcount_new_below_thresh = $result-&gt;num_hits_new( 1 );
 Purpose : Returns the number of new hits in this iteration that were not
           found in a previous iteration and are either below or above the
           the inclusion threshold.
           Corresponds to subset B in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : integer
 Args    : (optional) boolean, true if you want to get a count of just the new hits
           that are below the inclusion threshold.
</pre>
<p>See Also: num_hits, num_hits_old, &quot;Classification of Hits&quot;</p> <h3>num_hits_old</h3>
<pre> Title   : num_hits_old
 Usage   : my $hitcount_old = $result-&gt;num_hits_old;
         : my $hitcount_old_below_thresh = $result-&gt;num_hits_old( 1 );
 Purpose : Returns the number of new hits in this iteration that were
           found in a previous iteration and are either below or above the
           the inclusion threshold.
           Corresponds to subset C in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : integer
 Args    : (optional) boolean, true if you want to get a count of just the old hits
           that are below the inclusion threshold.
</pre>
<p>See Also: num_hits, num_hits_new, &quot;Classification of Hits&quot;</p> <h3>hits</h3>
<pre> Title    : hits
 Usage    : foreach( $obj-&gt;hits() ) { ... };
 Purpose  : Provides access to all hits, both new and old, and either
            below or above the inclusion threshold.
            Corresponds to subset A in the &quot;Classification of Hits&quot;
            documentation section of this module.
 Returns  : An array containing all HitI objects.
            Hits will be ordered according to their occurrence in the report
            unless otherwise specified.
 Args     : none
</pre>
<p>See Also: newhits, oldhits, &quot;Classification of Hits&quot;</p> <h3>newhits</h3>
<pre> Title    : newhits
 Usage    : foreach( $obj-&gt;newhits() ) { ... };
 Purpose  : Provides access to hits that were not found in a previous iteration
            and may be either below or above the inclusion threshold.
            Corresponds to subset B in the &quot;Classification of Hits&quot;
            documentation section of this module.
 Returns  : An array containing Bio::Search::Hit::HitI objects.
            Hits will be ordered according to their occurrence in the report
            unless otherwise specified.
 Args     : none
</pre>
<p>See Also: hits, oldhits, newhits_below_threshold + newhits_not_below_threshold, &quot;Classification of Hits&quot;</p> <h3>oldhits</h3>
<pre> Title    : oldhits
 Usage    : foreach( $obj-&gt;oldhits() ) { ... };
 Purpose  : Provides access to hits that were found in a previous iteration
            and are either below or above the inclusion threshold in the current iteration.
            Corresponds to subset C in the &quot;Classification of Hits&quot;
            documentation section of this module.
 Returns  : An array containing Bio::Search::Hit::HitI objects.
            Hits will be ordered according to their occurrence in the report
            unless otherwise specified.
 Args     : none
</pre>
<p>See Also: hits, newhits, oldhits_below_threshold, oldhits_newly_below_threshold, oldhits_not_below_threshold, &quot;Classification of Hits&quot;</p> <h3>newhits_below_threshold</h3>
<pre> Title   : newhits_below_threshold
 Usage   : foreach( $obj-&gt;newhits_below_threshold() ) { ... };
 Purpose : Provides access to hits that did not appear in a 
           previous iteration and are below threshold.
           Corresponds to subset D in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : An array containing Bio::Search::Hit::HitI objects.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: newhits_not_below_threshold, oldhits_newly_below_threshold, newhits, &quot;Classification of Hits&quot;</p> <h3>oldhits_below_threshold</h3>
<pre> Title   : oldhits_below_threshold
 Usage   : foreach( $obj-&gt;oldhits_below_threshold() ) { ... };
 Purpose : Provides access to hits that appeared in a 
           previous iteration below inclusion threshold and are still below threshold.
           Corresponds to subset H in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : An array containing Bio::Search::Hit::HitI objects.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: oldhits_not_below_threshold, oldhits_newly_below_threshold, oldhits, &quot;Classification of Hits&quot;</p> <h3>oldhits_newly_below_threshold</h3>
<pre> Title   : oldhits_newly_below_threshold
 Usage   : foreach( $obj-&gt;oldhits_newly_below_threshold() ) { ... };
 Purpose : Provides access to hits that appeared in a previous
           iteration above threshold but are below threshold in the 
           current iteration. Not applicable to the first iteration.
           Corresponds to subset I in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : An array containing Bio::Search::Hit::HitI objects.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: newhits_below_threshold, oldhits, &quot;Classification of Hits&quot;</p> <h3>oldhits_not_below_threshold</h3>
<pre> Title   : oldhits_not_below_threshold
 Usage   : foreach( $obj-&gt;oldhits_not_below_threshold() ) { ... };
 Purpose : Provides access to hits that appeared in a previous iteration
           not below threshold and are still not below threshold.
           Corresponds to subset G in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : An array containing Bio::Search::Hit::HitI objects.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: oldhits_below_threshold, oldhits, &quot;Classification of Hits&quot;</p> <h3>newhits_not_below_threshold</h3>
<pre> Title   : newhits_not_below_threshold
 Usage   : foreach( $obj-&gt;newhits_not_below_threshold() ) { ... };
 Purpose : Provides access to hits that did not appear in a 
           previous iteration and are not below threshold 
           in the current iteration.
           Corresponds to subset E in the &quot;Classification of Hits&quot;
           documentation section of this module.
 Returns : An array containing Bio::Search::Hit::HitI objects.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: newhits_below_threshold, newhits, &quot;Classification of Hits&quot;</p> <h3>hits_below_threshold</h3>
<pre> Title   : hits_below_threshold
 Usage   : foreach( $obj-&gt;hits_below_threshold() ) { ... };
 Purpose : Provides access to all hits, old and new, that are below the inclusion threshold.
           Corresponds to the union of subset D and subset F in the 
           &quot;Classification of Hits&quot; documentation section of this module.
 Returns : An array containing Bio::Search::Hit::HitI objects.
           Hits will be returned in the order in which they occur in the report
           unless otherwise specified.
 Args    : none
</pre>
<p>See Also: newhits_below_threshold, oldhits_newly_below_threshold, oldhits_below_threshold, &quot;Classification of Hits&quot;</p> <h3>add_hit</h3>
<pre> Title   : add_hit
 Usage   : $report-&gt;add_hit(-hit             =&gt;$hit_obj,
                            -old             =&gt;$boolean,
                            -below_threshold =&gt;$boolean,
                            -newly_below     =&gt;$boolean )
 Purpose : Adds a HitI to the stored list of hits
 Returns : Number of HitI currently stored for the class of the added hit.
 Args    : Tagged values, the only required one is -hit. All others are used
           only for PSI-BLAST reports.
           -hit =&gt; Bio::Search::Hit::HitI object
           -old =&gt; boolean, true indicates that the hit was found 
                   in a previous iteration. Default=false.
           -below_threshold =&gt; boolean, true indicates that the hit is below
                   the inclusion threshold.
           -newly_below =&gt; boolean, true indicates that the hit is below
                   the inclusion threshold in this iteration but was above
                   the inclusion threshold in a previous iteration. 
                   Only appropriate for old hits. Default=false.
 Throws  : Bio::Root::BadParameter if the hit is not a
           Bio::Search::Hit::HitI.
           Bio::Root::BadParameter if -old=&gt;false and -newly_below=&gt;true.
</pre> <h3>get_hit</h3>
<pre> Title   : get_hit
 Usage   : $hit = $report-&gt;get_hit( $hit_name )
 Purpose : Gets a HitI object given its name 
           if a hit with this name exists within this Iteration.
 Returns : Bio::Search::Hit::HitI object or undef if there is no such hit.
 Args    : $hit_name = string containing name of the hit
 Throws  : n/a
</pre>
<p>The name string must be the same as that returned by <b>Bio::Search::Hit::HitI::name()</b>.</p>
<p>The lookup should be case-insensitive.</p>
