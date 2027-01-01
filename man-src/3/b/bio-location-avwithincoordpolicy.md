---
title: "Bio::Location::AvWithinCoordPolicy(3)"
name: "bio-location-avwithincoordpolicy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-location-avwithincoordpolicy/"
description: "Bio::Location::AvWithinCoordPolicy – class implementing Bio::Location::CoordinatePolicy as the average for WITHIN and the widest possible and reasonable range otherwise"
---

<p>Bio::Location::AvWithinCoordPolicy – class implementing Bio::Location::CoordinatePolicy as the average for WITHIN and the widest possible and reasonable range otherwise</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Location::CoordinatePolicyI</code></pre><h2>DESCRIPTION</h2>
<p>CoordinatePolicyI implementing objects are used by Bio::LocationI implementing objects to determine integer-valued coordinates when asked for it.</p>
<p>This class will compute the coordinates such that for fuzzy locations of type WITHIN and BETWEEN the average of the two limits will be returned, and for all other locations it will return the widest possible range, but by using some common sense. This means that e.g. locations like &quot;&lt;5..100&quot; (start before position 5) will return 5 as start (returned values have to be positive integers).</p> <h2>FEEDBACK</h2>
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
<p>Email &lt;hlapp-at-gmx-dot-net&gt;, &lt;jason-at-bioperl-dot-org&gt;</p> <h2>APPENDIX</h2>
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
