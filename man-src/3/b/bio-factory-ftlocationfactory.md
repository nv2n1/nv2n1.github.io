---
title: "Bio::Factory::FTLocationFactory(3)"
name: "bio-factory-ftlocationfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-ftlocationfactory/"
description: "Bio::Factory::FTLocationFactory – A FeatureTable Location Parser"
---

<p>Bio::Factory::FTLocationFactory – A FeatureTable Location Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    # parse a string into a location object
    $loc = Bio::Factory::FTLocationFactory-&gt;from_string("join(100..200, 
                                                         400..500");</code></pre><h2>DESCRIPTION</h2>
<p>Implementation of string-encoded location parsing for the Genbank feature table encoding of locations.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org Chris Fields, cjfields-at-uiuc-dot-edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Factory::FTLocationFactory-&gt;new();
 Function: Builds a new Bio::Factory::FTLocationFactory object 
 Returns : an instance of Bio::Factory::FTLocationFactory
 Args    :
</pre> <h3>from_string</h3>
<pre> Title   : from_string
 Usage   : $loc = $locfactory-&gt;from_string(&quot;100..200&quot;);
 Function: Parses the given string and returns a Bio::LocationI implementing
           object representing the location encoded by the string.
           This implementation parses the Genbank feature table
           encoding of locations.
 Example :
 Returns : A Bio::LocationI implementing object.
 Args    : A string.
</pre> <h3>_parse_location</h3>
<pre> Title   : _parse_location
 Usage   : $loc = $locfactory-&gt;_parse_location( $loc_string)
 Function: Parses the given location string and returns a location object 
           with start() and end() and strand() set appropriately.
           Note that this method is private.
 Returns : A Bio::LocationI implementing object or undef on failure
 Args    : location string
</pre>
