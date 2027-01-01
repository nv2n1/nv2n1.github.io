---
title: "Bio::Location::Simple(3)"
name: "bio-location-simple"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-location-simple/"
description: "Bio::Location::Simple – Implementation of a Simple Location on a Sequence"
---

<p>Bio::Location::Simple – Implementation of a Simple Location on a Sequence</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Location::Simple;
    my $location = Bio::Location::Simple-&gt;new(
        -start  =&gt; 1,
        -end    =&gt; 100,
        -strand =&gt; 1,
    );
    if( $location-&gt;strand == -1 ) {
        printf "complement(%d..%d)\n", $location-&gt;start, $location-&gt;end;
    } else {
        printf "%d..%d\n", $location-&gt;start, $location-&gt;end;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of Bio::LocationI to manage exact location information on a Sequence: '22' or '12..15' or '16^17'.</p>
<p>You can test the type of the location using <b>length()</b> function () or directly <b>location_type()</b> which can one of two values: 'EXACT' or 'IN-BETWEEN'.</p> <h2>FEEDBACK</h2>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>start</h3>
<pre>  Title   : start
  Usage   : $start = $loc-&gt;start();
  Function: get/set the start of this range
  Returns : the start of this range
  Args    : optionally allows the start to be set
            using $loc-&gt;start($start)
</pre> <h3>end</h3>
<pre>  Title   : end
  Usage   : $end = $loc-&gt;end();
  Function: get/set the end of this range
  Returns : the end of this range
  Args    : optionally allows the end to be set
          : using $loc-&gt;end($start)
  Note    : If start is set but end is undefined, this now assumes that start
            is the same as end but throws a warning (i.e. it assumes this is
            a possible error). If start is undefined, this now throws an
            exception.
</pre> <h3>strand</h3>
<pre>  Title   : strand
  Usage   : $strand = $loc-&gt;strand();
  Function: get/set the strand of this range
  Returns : the strandedness (-1, 0, +1)
  Args    : optionally allows the strand to be set
          : using $loc-&gt;strand($strand)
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
  Returns : type of position coded as text 
            ('BEFORE', 'AFTER', 'EXACT','WITHIN', 'BETWEEN')
  Args    : none
</pre> <h3>location_type</h3>
<pre>  Title   : location_type
  Usage   : my $location_type = $location-&gt;location_type();
  Function: Get location type encoded as text
  Returns : string ('EXACT' or 'IN-BETWEEN')
  Args    : 'EXACT' or '..' or 'IN-BETWEEN' or '^'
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
