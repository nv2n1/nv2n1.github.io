---
title: "Bio::Location::FuzzyLocationI(3)"
name: "bio-location-fuzzylocationi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-location-fuzzylocationi/"
description: "Bio::Location::FuzzyLocationI – Abstract interface of a Location on a Sequence which has unclear start/end location"
---

<p>Bio::Location::FuzzyLocationI – Abstract interface of a Location on a Sequence which has unclear start/end location</p> <h2>SYNOPSIS</h2>
<pre><code>    # Get a FuzzyLocationI object somehow
    print "Fuzzy FT location string is ", $location-&gt;to_FTstring();
    print "location is of the type ", $location-&gt;loc_type, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This interface encapsulates the necessary methods for representing a Fuzzy Location, one that does not have clear start and/or end points. This will initially serve to handle features from Genbank/EMBL feature tables that are written as 1^100 meaning between bases 1 and 100 or &lt;100..300 meaning it starts somewhere before 100. Advanced implementations of this interface may be able to handle the necessary logic of overlaps/intersection/contains/union. It was constructed to handle fuzzy locations that can be represented in Genbank/EMBL.</p> <h2>FEEDBACK</h2>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>LocationI methods</h2> <h3>location_type</h3>
<pre>  Title   : loc_type
  Usage   : my $location_type = $location-&gt;location_type();
  Function: Get location type encoded as text
  Returns : string ('EXACT', 'WITHIN', 'IN-BETWEEN')
  Args    : none
</pre> <h2>Bio::LocationI methods</h2>
<p>Bio::LocationI methods follow</p> <h3>min_start</h3>
<pre>  Title   : min_start
  Usage   : my $minstart = $location-&gt;min_start();
  Function: Get minimum starting location of feature startpoint   
  Returns : integer or undef if no maximum starting point.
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
</pre> <h3>seq_id</h3>
<pre>  Title   : seq_id
  Usage   : my $seqid = $location-&gt;seq_id();
  Function: Get/Set seq_id that location refers to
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
</pre>
