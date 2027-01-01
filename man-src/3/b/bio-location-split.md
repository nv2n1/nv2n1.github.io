---
title: "Bio::Location::Split(3)"
name: "bio-location-split"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-location-split/"
description: "Bio::Location::Split – Implementation of a Location on a Sequence which has multiple locations (start/end points)"
---

<p>Bio::Location::Split – Implementation of a Location on a Sequence which has multiple locations (start/end points)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Location::Split;
    my $splitlocation = Bio::Location::Split-&gt;new();
    $splitlocation-&gt;add_sub_Location(Bio::Location::Simple-&gt;new(-start=&gt;1,
                                                               -end=&gt;30,
                                                               -strand=&gt;1));
    $splitlocation-&gt;add_sub_Location(Bio::Location::Simple-&gt;new(-start=&gt;50,
                                                               -end=&gt;61,
                                                               -strand=&gt;1));   
    my @sublocs = $splitlocation-&gt;sub_Location();
    my $count = 1;
    # print the start/end points of the sub locations
    foreach my $location ( sort { $a-&gt;start &lt;=&gt; $b-&gt;start } 
                           @sublocs ) {
        printf "sub feature %d [%d..%d]\n", 
               $count, $location-&gt;start,$location-&gt;end, "\n";
        $count++;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This implementation handles locations which span more than one start/end location, or and/or lie on different sequences, and can work with split locations that depend on the specific order of the sublocations ('join') or don't have a specific order but represent a feature spanning noncontiguous sublocations ('order', 'bond').</p>
<p>Note that the order in which sublocations are added may be very important, depending on the specific split location type. For instance, a 'join' must have the sublocations added in the order that one expects to join the sublocations, whereas all other types are sorted based on the sequence location.</p> <h2>FEEDBACK</h2>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-AT-bioperl_DOT_org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>each_Location</h3>
<pre> Title   : each_Location
 Usage   : @locations = $locObject-&gt;each_Location($order);
 Function: Conserved function call across Location:: modules - will
           return an array containing the component Location(s) in
           that object, regardless if the calling object is itself a
           single location or one containing sublocations.
 Returns : an array of Bio::LocationI implementing objects
 Args    : Optional sort order to be passed to sub_Location()
</pre> <h3>sub_Location</h3>
<pre> Title   : sub_Location
 Usage   : @sublocs = $splitloc-&gt;sub_Location();
 Function: Returns the array of sublocations making up this compound (split)
           location. Those sublocations referring to the same sequence as
           the root split location will be sorted by start position (forward
           sort) or end position (reverse sort) and come first (before
           those on other sequences).
           The sort order can be optionally specified or suppressed by the
           value of the first argument. The default is no sort.
 Returns : an array of Bio::LocationI implementing objects
 Args    : Optionally 1, 0, or -1 for specifying a forward, no, or reverse
           sort order
</pre> <h3>add_sub_Location</h3>
<pre> Title   : add_sub_Location
 Usage   : $splitloc-&gt;add_sub_Location(@locationIobjs);
 Function: add an additional sublocation
 Returns : number of current sub locations
 Args    : list of Bio::LocationI implementing object(s) to add
</pre> <h3>splittype</h3>
<pre>  Title   : splittype
  Usage   : $splittype = $location-&gt;splittype();
  Function: get/set the split splittype
  Returns : the splittype of split feature (join, order)
  Args    : splittype to set
</pre> <h3>is_single_sequence</h3>
<pre>  Title   : is_single_sequence
  Usage   : if($splitloc-&gt;is_single_sequence()) {
                print &quot;Location object $splitloc is split &quot;.
                      &quot;but only across a single sequence\n&quot;;
            }
  Function: Determine whether this location is split across a single or
            multiple sequences.
            This implementation ignores (sub-)locations that do not define
            seq_id(). The same holds true for the root location.
  Returns : TRUE if all sublocations lie on the same sequence as the root
            location (feature), and FALSE otherwise.
  Args    : none
</pre> <h3>guide_strand</h3>
<pre>  Title   : guide_strand
  Usage   : $str = $loc-&gt;guide_strand();
  Function: Get/Set the guide strand.  Of use only if the split type is
            a 'join' (this helps determine the order of sublocation
                        retrieval)
  Returns : value of guide strand (1, -1, or undef)
  Args    : new value (-1 or 1, optional)
</pre> <h2>LocationI methods</h2> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $obj-&gt;strand($newval)
 Function: For SplitLocations, setting the strand of the container
           (this object) is a short-cut for setting the strand of all
           sublocations.
           In get-mode, checks if no sub-location is remote, and if
           all have the same strand. If so, it returns that shared
           strand value. Otherwise it returns undef.
 Example : 
 Returns : on get, value of strand if identical between sublocations 
           (-1, 1, or undef)
 Args    : new value (-1 or 1, optional)
</pre> <h3>flip_strand</h3>
<pre>  Title   : flip_strand
  Usage   : $location-&gt;flip_strand();
  Function: Flip-flop a strand to the opposite.  Also sets Split strand
            to be consistent with the sublocation strands
            (1, -1 or undef for mixed strand values)
  Returns : None
  Args    : None
</pre> <h3>start</h3>
<pre>  Title   : start
  Usage   : $start = $location-&gt;start();
  Function: get the starting point of the first (sorted) sublocation
  Returns : integer
  Args    : none
</pre> <h3>end</h3>
<pre>  Title   : end
  Usage   : $end = $location-&gt;end();
  Function: get the ending point of the last (sorted) sublocation
  Returns : integer
  Args    : none
</pre> <h3>min_start</h3>
<pre>  Title   : min_start
  Usage   : $min_start = $location-&gt;min_start();
  Function: get the minimum starting point
  Returns : the minimum starting point from the contained sublocations
  Args    : none
</pre> <h3>max_start</h3>
<pre>  Title   : max_start
  Usage   : my $maxstart = $location-&gt;max_start();
  Function: Get maximum starting location of feature startpoint  
  Returns : integer or undef if no maximum starting point.
  Args    : none
</pre> <h3>start_pos_type</h3>
<pre>  Title   : start_pos_type
  Usage   : my $start_pos_type = $location-&gt;start_pos_type();
  Function: Get start position type (ie &lt;,&gt;, ^) 
  Returns : type of position coded as text 
            ('BEFORE', 'AFTER', 'EXACT','WITHIN', 'BETWEEN')
  Args    : none
</pre> <h3>min_end</h3>
<pre>  Title   : min_end
  Usage   : my $minend = $location-&gt;min_end();
  Function: Get minimum ending location of feature endpoint 
  Returns : integer or undef if no minimum ending point.
  Args    : none
</pre> <h3>max_end</h3>
<pre>  Title   : max_end
  Usage   : my $maxend = $location-&gt;max_end();
  Function: Get maximum ending location of feature endpoint 
  Returns : integer or undef if no maximum ending point.
  Args    : none
</pre> <h3>end_pos_type</h3>
<pre>  Title   : end_pos_type
  Usage   : my $end_pos_type = $location-&gt;end_pos_type();
  Function: Get end position type (ie &lt;,&gt;, ^) 
  Returns : type of position coded as text 
            ('BEFORE', 'AFTER', 'EXACT','WITHIN', 'BETWEEN')
  Args    : none
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : $len = $loc-&gt;length();
 Function: get the length in the coordinate space this location spans
 Example :
 Returns : an integer
 Args    : none
</pre> <h3>seq_id</h3>
<pre>  Title   : seq_id
  Usage   : my $seqid = $location-&gt;seq_id();
  Function: Get/Set seq_id that location refers to
            We override this here in order to propagate to all sublocations
            which are not remote (provided this root is not remote either)
  Returns : seq_id
  Args    : [optional] seq_id value to set
</pre> <h3>coordinate_policy</h3>
<pre>  Title   : coordinate_policy
  Usage   : $policy = $location-&gt;coordinate_policy();
            $location-&gt;coordinate_policy($mypolicy); # set may not be possible
  Function: Get the coordinate computing policy employed by this object.
            See Bio::Location::CoordinatePolicyI for documentation about
            the policy object and its use.
            The interface *does not* require implementing classes to accept
            setting of a different policy. The implementation provided here
            does, however, allow one to do so.
            Implementors of this interface are expected to initialize every
            new instance with a CoordinatePolicyI object. The implementation
            provided here will return a default policy object if none has
            been set yet. To change this default policy object call this
            method as a class method with an appropriate argument. Note that
            in this case only subsequently created Location objects will be
            affected.
  Returns : A Bio::Location::CoordinatePolicyI implementing object.
  Args    : On set, a Bio::Location::CoordinatePolicyI implementing object.
</pre> <h3>to_FTstring</h3>
<pre>  Title   : to_FTstring
  Usage   : my $locstr = $location-&gt;to_FTstring()
  Function: returns the FeatureTable string of this location
  Returns : string
  Args    : none
</pre> <h3>valid_Location</h3>
<pre> Title   : valid_Location
 Usage   : if ($location-&gt;valid_location) {...};
 Function: boolean method to determine whether location is considered valid
           (has minimum requirements for Simple implementation)
 Returns : Boolean value: true if location is valid, false otherwise
 Args    : none
</pre>
