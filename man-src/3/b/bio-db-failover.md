---
title: "Bio::DB::Failover(3)"
name: "bio-db-failover"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-failover/"
description: "Bio::DB::Failover – A Bio::DB::RandomAccessI compliant class which wraps a prioritized list of DBs"
---

<p>Bio::DB::Failover – A Bio::DB::RandomAccessI compliant class which wraps a prioritized list of DBs</p> <h2>SYNOPSIS</h2>
<pre><code>    $failover = Bio::DB::Failover-&gt;new();
    $failover-&gt;add_database($db);
    # fail over Bio::DB::RandomAccessI.pm
    # this will check each database in priority, returning when
    # the first one succeeds
    $seq = $failover-&gt;get_Seq_by_id($id);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fail over access to a set of Bio::DB::RandomAccessI objects.</p> <h2>CONTACT</h2>
<p>Ewan Birney &lt;birney@ebi.ac.uk&gt; originally wrote this class.</p> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>add_database</h3>
<pre> Title   : add_database
 Usage   : add_database(%db)
 Function: Adds a database to the Failover object
 Returns : Count of number of databases
 Args    : Array of db resources
 Throws  : Not a RandomAccessI exception
</pre> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN')
 Function: Gets a Bio::Seq object by its name
 Returns : a Bio::Seq object
 Args    : the id (as a string) of a sequence
 Throws  : &quot;no id&quot; exception
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $seq = $db-&gt;get_Seq_by_acc('X77802');
 Function: Gets a Bio::Seq object by accession number
 Returns : A Bio::Seq object
 Args    : accession number (as a string)
 Throws  : &quot;no id&quot; exception
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_acc('X77802.2');
 Function: Gets a Bio::Seq object by versioned accession number
 Returns : A Bio::Seq object
 Args    : accession number (as a string)
 Throws  : &quot;acc does not exist&quot; exception
</pre>
