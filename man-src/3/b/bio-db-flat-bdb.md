---
title: "Bio::DB::Flat::BDB(3)"
name: "bio-db-flat-bdb"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-flat-bdb/"
description: "Bio::DB::Flat::BDB – Interface for BioHackathon standard BDB-indexed flat file"
---

<p>Bio::DB::Flat::BDB – Interface for BioHackathon standard BDB-indexed flat file</p> <h2>SYNOPSIS</h2>
<pre><code>  #You should not be using this module directly.</code></pre><p>See Bio::DB::Flat.</p><h2>DESCRIPTION</h2>
<p>This object provides the basic mechanism to associate positions in files with primary and secondary name spaces. Unlike Bio::Index::Abstract (see Bio::Index::Abstract), this is specialized to work with the BerkeleyDB-indexed &quot;common&quot; flat file format worked out at the 2002 BioHackathon.</p>
<p>This object is the guts to the mechanism, which will be used by the specific objects inheriting from it.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email - lstein@cshl.org</p> <h2>SEE ALSO</h2>
<p>Bio::DB::Flat,</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with an &quot;_&quot; (underscore).</p> <h3>get_PrimarySeq_stream</h3>
<pre> Title   : get_PrimarySeq_stream
 Usage   : $stream = get_PrimarySeq_stream
 Function: Makes a Bio::DB::SeqStreamI compliant object
           which provides a single method, next_primary_seq
 Returns : Bio::DB::SeqStreamI
 Args    : none
</pre> <h3>get_all_primary_ids</h3>
<pre> Title   : get_all_primary_ids
 Usage   : @ids = $seqdb-&gt;get_all_primary_ids()
 Function: gives an array of all the primary_ids of the
           sequence objects in the database.
 Example :
 Returns : an array of strings
 Args    : none
</pre> <h3>To Be Implemented in Subclasses</h3>
<p>The following methods MUST be implemented by subclasses.</p> <h3>May Be Overridden in Subclasses</h3>
<p>The following methods MAY be overridden by subclasses.</p>
