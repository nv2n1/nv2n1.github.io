---
title: "Bio::DB::RandomAccessI(3)"
name: "bio-db-randomaccessi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-randomaccessi/"
description: "Bio::DB::RandomAccessI – Abstract interface for a sequence database"
---

<p>Bio::DB::RandomAccessI – Abstract interface for a sequence database</p> <h2>SYNOPSIS</h2>
<pre><code>  #
  # get a database object somehow using a concrete class
  #
  $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN');
  #
  # $seq is a Bio::Seq object
  #</code></pre><h2>DESCRIPTION</h2>
<p>This is a pure interface class - in other words, all this does is define methods which other (concrete) classes will actually implement.</p>
<p>The Bio::DB::RandomAccessI class defines what methods a generic database class should have. At the moment it is just the ability to make Bio::Seq objects from a name (id) or an accession number.</p> <h2>CONTACT</h2>
<p>Ewan Birney &lt;birney@ebi.ac.uk&gt; originally wrote this class.</p> <h3>Support</h3>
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
 Returns : a Bio::Seq object or undef if not found
 Args    : the id (as a string) of a sequence,
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $seq = $db-&gt;get_Seq_by_acc('X77802');
           $seq = $db-&gt;get_Seq_by_acc(Locus =&gt; 'X77802');
 Function: Gets a Bio::Seq object by accession number
 Returns : A Bio::Seq object or undef if not found
 Args    : accession number (as a string), or a two
               element list consisting of namespace=&gt;accession
 Throws  : &quot;more than one sequences correspond to this accession&quot;
            if the accession maps to multiple primary ids and
            method is called in a scalar context
</pre>
<p>NOTE: The two-element form allows you to choose the namespace for the accession number.</p> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by sequence version
 Returns : A Bio::Seq object
 Args    : accession.version (as a string)
 Throws  : &quot;acc.version does not exist&quot; exception
</pre>
