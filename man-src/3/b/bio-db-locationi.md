---
title: "Bio::DB::LocationI(3)"
name: "bio-db-locationi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-locationi/"
description: "Bio::DB::LocationI – A RandomAccessI-like abstract interface for retrieving location data from a sequence database and returning Bio::LocationI objects"
---

<p>Bio::DB::LocationI – A RandomAccessI-like abstract interface for retrieving location data from a sequence database and returning Bio::LocationI objects</p> <h2>SYNOPSIS</h2>
<pre><code>  #
  # get a database object somehow using a concrete class
  #
  $loc = $db-&gt;get_Location_by_id('123456');
  #
  # $loc is a Bio::LocationI object
  #</code></pre><h2>DESCRIPTION</h2>
<p>This is a pure interface class - in other words, all this does is define methods which other (concrete) classes will actually implement.</p>
<p>The Bio::DB::LocationI class defines methods used to retrieve location data from a sequence. This is returned in the form of Bio::LocationI objects, which can include:</p>
<p>Bio::Location::Simple Bio::Location::Fuzzy Bio::Location::Split</p>
<p>At the moment it is just the ability to make Bio::LocationI objects from a name or unique id (id), an accession number (acc), and so on.</p> <h2>CONTACT</h2>
<p>Ewan Birney originally wrote Bio::DB::RandomAccessI, from which this class is based.</p> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@lists.open-bio.org               - General discussion
  http://bioperl.org/Support.html  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web.</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Email cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_Location_by_id</h3>
<pre> Title   : get_Location_by_id
 Usage   : $loc = $db-&gt;get_Location_by_id('123456')
 Function: Gets a Bio::LocationI-implementing object by its name (id)
 Returns : a Bio::LocationI object or undef if not found
 Args    : the id (as a string) of a sequence
</pre> <h3>get_Location_by_acc</h3>
<pre> Title   : get_Location_by_acc
 Usage   : $loc = $db-&gt;get_Location_by_acc('X77802');
 Function: Gets a Bio::LocationI object by accession number
 Returns : A Bio::LocationI object or undef if not found
 Args    : accession number (as a string)
 Throws  : &quot;more than one sequences correspond to this accession&quot;
            if the accession maps to multiple primary ids and
            method is called in a scalar context
</pre> <h3>get_Location_by_version</h3>
<pre> Title   : get_Location_by_version
 Usage   : $loc = $db-&gt;get_Location_by_version('X77802.1');
 Function: Gets a Bio::LocationI object by sequence version
 Returns : A Bio::LocationI object
 Args    : accession.version (as a string)
 Throws  : &quot;acc.version does not exist&quot; exception
</pre>
