---
title: "Bio::DB::InMemoryCache(3)"
name: "bio-db-inmemorycache"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-inmemorycache/"
description: "Bio::DB::InMemoryCache – Abstract interface for a sequence database"
---

<p>Bio::DB::InMemoryCache – Abstract interface for a sequence database</p> <h2>SYNOPSIS</h2>
<pre><code>  $cachedb = Bio::DB::InMemoryCache-&gt;new( -seqdb =&gt; $real_db,
                                          -number =&gt; 1000);
  #
  # get a database object somehow using a concrete class
  #
  $seq = $cachedb-&gt;get_Seq_by_id('ROA1_HUMAN');
  #
  # $seq is a Bio::Seq object
  #</code></pre><h2>DESCRIPTION</h2>
<p>This is a memory cache system which saves the objects returned by Bio::DB::RandomAccessI in memory to a hard limit of sequences.</p> <h2>CONTACT</h2>
<p>Ewan Birney &lt;birney@ebi.ac.uk&gt;</p> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN')
 Function: Gets a Bio::Seq object by its name
 Returns : a Bio::Seq object
 Args    : the id (as a string) of a sequence
 Throws  : &quot;id does not exist&quot; exception
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $seq = $db-&gt;get_Seq_by_acc('X77802');
 Function: Gets a Bio::Seq object by accession number
 Returns : A Bio::Seq object
 Args    : accession number (as a string)
 Throws  : &quot;acc does not exist&quot; exception
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by sequence version
 Returns : A Bio::Seq object
 Args    : accession.version (as a string)
 Throws  : &quot;acc.version does not exist&quot; exception
</pre>
