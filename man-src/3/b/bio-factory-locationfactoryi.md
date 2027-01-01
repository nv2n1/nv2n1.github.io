---
title: "Bio::Factory::LocationFactoryI(3)"
name: "bio-factory-locationfactoryi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-locationfactoryi/"
description: "Bio::Factory::LocationFactoryI – A factory interface for generating locations from a string"
---

<p>Bio::Factory::LocationFactoryI – A factory interface for generating locations from a string</p> <h2>SYNOPSIS</h2>
<pre><code> # Do not use directly, see Bio::Factory::LocationFactory for example
 use Bio::Factory::FTLocationFactory;
 my $locfact = Bio::Factory::FTLocationFactory-&gt;new();
 my $location = $locfact-&gt;from_string("1..200");
 print $location-&gt;start(), " ", $location-&gt;end(), " ", $location-&gt;strand,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>An interface for Location Factories which generate Bio::LocationI objects from a string.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>from_string</h3>
<pre> Title   : from_string
 Usage   : $loc = $locfactory-&gt;from_string(&quot;100..200&quot;);
 Function: Parses the given string and returns a Bio::LocationI implementing
           object representing the location encoded by the string.
           Different implementations may support different encodings. An
           example of a commonly used encoding is the Genbank feature table
           encoding of locations.
 Example :
 Returns : A Bio::LocationI implementing object.
 Args    : A string.
</pre>
