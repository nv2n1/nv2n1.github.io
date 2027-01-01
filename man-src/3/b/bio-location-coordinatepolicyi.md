---
title: "Bio::Location::CoordinatePolicyI(3)"
name: "bio-location-coordinatepolicyi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-location-coordinatepolicyi/"
description: "Bio::Location::CoordinatePolicyI – Abstract interface for objects implementing a certain policy of computing integer-valued coordinates of a Location"
---

<p>Bio::Location::CoordinatePolicyI – Abstract interface for objects implementing a certain policy of computing integer-valued coordinates of a Location</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a location, e.g., from a SeqFeature
    $location = $feature-&gt;location();
    # examine its coordinate computation policy
    print "Location of feature ", $feature-&gt;primary_tag(), " employs a ",
          ref($location-&gt;coordinate_policy()), 
          " instance for coordinate computation\n";
    # change the policy, e.g. because the user chose to do so
    $location-&gt;coordinate_policy(Bio::Location::NarrowestCoordPolicy-&gt;new());</code></pre><h2>DESCRIPTION</h2>
<p>Objects implementing this interface are used by Bio::LocationI implementing objects to determine integer-valued coordinates when asked for it. While this may seem trivial for simple locations, there are different ways to do it for fuzzy or compound (split) locations. Classes implementing this interface implement a certain policy, like 'always widest range', 'always smallest range', 'mean for BETWEEN locations', etc. By installing a different policy object in a Location object, the behaviour of coordinate computation can be changed on-the-fly, and with a single line of code client-side.</p> <h2>FEEDBACK</h2>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp, Jason Stajich</h2>
<p>Email hlapp@gmx.net, jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>start</h3>
<pre>  Title   : start
  Usage   : $start = $policy-&gt;start($location);
  Function: Get the integer-valued start coordinate of the given location as
            computed by this computation policy.
  Returns : A positive integer number.
  Args    : A Bio::LocationI implementing object.
</pre> <h3>end</h3>
<pre>  Title   : end
  Usage   : $end = $policy-&gt;end($location);
  Function: Get the integer-valued end coordinate of the given location as
            computed by this computation policy.
  Returns : A positive integer number.
  Args    : A Bio::LocationI implementing object.
</pre>
