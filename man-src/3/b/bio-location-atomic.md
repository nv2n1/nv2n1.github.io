---
title: "Bio::Location::Atomic(3)"
name: "bio-location-atomic"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-location-atomic/"
description: "Bio::Location::Atomic – Implementation of a Atomic Location on a Sequence"
---

<p>Bio::Location::Atomic – Implementation of a Atomic Location on a Sequence</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Location::Atomic;
    my $location = Bio::Location::Atomic-&gt;new(-start =&gt; 1, -end =&gt; 100,
                                             -strand =&gt; 1 );
    if( $location-&gt;strand == -1 ) {
        printf "complement(%d..%d)\n", $location-&gt;start, $location-&gt;end;
    } else {
        printf "%d..%d\n", $location-&gt;start, $location-&gt;end;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of Bio::LocationI to manage simple location information on a Sequence.</p> <h2>FEEDBACK</h2>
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
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>start</h3>
<pre>  Title   : start
  Usage   : $start = $loc-&gt;start();
  Function: get/set the start of this range
  Returns : the start of this range
  Args    : optionally allows the start to be set
          : using $loc-&gt;start($start)
</pre> <h3>end</h3>
<pre>  Title   : end
  Usage   : $end = $loc-&gt;end();
  Function: get/set the end of this range
  Returns : the end of this range
  Args    : optionally allows the end to be set
          : using $loc-&gt;end($start)
</pre> <h3>strand</h3>
<pre>  Title   : strand
  Usage   : $strand = $loc-&gt;strand();
  Function: get/set the strand of this range
  Returns : the strandidness (-1, 0, +1)
  Args    : optionally allows the strand to be set
          : using $loc-&gt;strand($strand)
</pre> <h3>flip_strand</h3>
<pre>  Title   : flip_strand
  Usage   : $location-&gt;flip_strand();
  Function: Flip-flop a strand to the opposite
  Returns : None
  Args    : None
</pre> <h3>seq_id</h3>
<pre>  Title   : seq_id
  Usage   : my $seqid = $location-&gt;seq_id();
  Function: Get/Set seq_id that location refers to
  Returns : seq_id (a string)
  Args    : [optional] seq_id value to set
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : $len = $loc-&gt;length();
 Function: get the length in the coordinate space this location spans
 Example :
 Returns : an integer
 Args    : none
</pre> <h3>min_start</h3>
<pre>  Title   : min_start
  Usage   : my $minstart = $location-&gt;min_start();
  Function: Get minimum starting location of feature startpoint   
  Returns : integer or undef if no minimum starting point.
  Args    : none
</pre> <h3>max_start</h3>
<pre>  Title   : max_start
  Usage   : my $maxstart = $location-&gt;max_start();
  Function: Get maximum starting location of feature startpoint.
            In this implementation this is exactly the same as min_start().
  Returns : integer or undef if no maximum starting point.
  Args    : none
</pre> <h3>start_pos_type</h3>
<pre>  Title   : start_pos_type
  Usage   : my $start_pos_type = $location-&gt;start_pos_type();
  Function: Get start position type (ie &lt;,&gt;, ^).
            In this implementation this will always be 'EXACT'.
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
            In this implementation this is exactly the same as min_end().
  Returns : integer or undef if no maximum ending point.
  Args    : none
</pre> <h3>end_pos_type</h3>
<pre>  Title   : end_pos_type
  Usage   : my $end_pos_type = $location-&gt;end_pos_type();
  Function: Get end position type (ie &lt;,&gt;, ^) 
            In this implementation this will always be 'EXACT'.
  Returns : type of position coded as text 
            ('BEFORE', 'AFTER', 'EXACT','WITHIN', 'BETWEEN')
  Args    : none
</pre> <h3>location_type</h3>
<pre>  Title   : location_type
  Usage   : my $location_type = $location-&gt;location_type();
  Function: Get location type encoded as text
  Returns : string ('EXACT', 'WITHIN', 'IN-BETWEEN')
  Args    : none
</pre> <h3>is_remote</h3>
<pre> Title   : is_remote
 Usage   : $is_remote_loc = $loc-&gt;is_remote()
 Function: Whether or not a location is a remote location.
           A location is said to be remote if it is on a different
           'object' than the object which 'has' this
           location. Typically, features on a sequence will sometimes
           have a remote location, which means that the location of
           the feature is on a different sequence than the one that is
           attached to the feature. In such a case, $loc-&gt;seq_id will
           be different from $feat-&gt;seq_id (usually they will be the
           same).
           While this may sound weird, it reflects the location of the
           kind of AL445212.9:83662..166657 which can be found in GenBank/EMBL
           feature tables.
 Example : 
 Returns : TRUE if the location is a remote location, and FALSE otherwise
 Args    : Value to set to
</pre> <h3>each_Location</h3>
<pre> Title   : each_Location
 Usage   : @locations = $locObject-&gt;each_Location($order);
 Function: Conserved function call across Location:: modules - will
           return an array containing the component Location(s) in
           that object, regardless if the calling object is itself a
           single location or one containing sublocations.
 Returns : an array of Bio::LocationI implementing objects - for
           Simple locations, the return value is just itself.
 Args    :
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
</pre> <h3>coordinate_policy</h3>
<pre>  Title   : coordinate_policy
  Usage   : $policy = $location-&gt;coordinate_policy();
            $location-&gt;coordinate_policy($mypolicy); # set may not be possible
  Function: Get the coordinate computing policy employed by this object.
            See L&lt;Bio::Location::CoordinatePolicyI&gt; for documentation
            about the policy object and its use.
            The interface *does not* require implementing classes to
            accept setting of a different policy. The implementation
            provided here does, however, allow one to do so.
            Implementors of this interface are expected to initialize
            every new instance with a
            L&lt;Bio::Location::CoordinatePolicyI&gt; object. The
            implementation provided here will return a default policy
            object if none has been set yet. To change this default
            policy object call this method as a class method with an
            appropriate argument. Note that in this case only
            subsequently created Location objects will be affected.
  Returns : A L&lt;Bio::Location::CoordinatePolicyI&gt; implementing object.
  Args    : On set, a L&lt;Bio::Location::CoordinatePolicyI&gt; implementing object.
</pre>
<p>See Bio::Location::CoordinatePolicyI for more information</p> <h3>trunc</h3>
<pre>  Title   : trunc
        Usage   : $trunc_location = $location-&gt;trunc($start, $end, $relative_ori);
        Function: To truncate a location and keep annotations and features
                  within the truncated segment intact.
                                                This might do things differently where the truncation
                                                splits the location in half.
        CAVEAT  : As yet, this is an untested and unannounced method. Use
                  with caution!
        Returns : A L&lt;Bio::Location::Atomic&gt; object.
        Args    : The start and end position for the trunction, and the relative
                  orientation.
</pre>
