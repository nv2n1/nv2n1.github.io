---
title: "Bio::DB::FileCache(3)"
name: "bio-db-filecache"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-filecache/"
description: "Bio::DB::FileCache – In file cache for BioSeq objects"
---

<p>Bio::DB::FileCache – In file cache for BioSeq objects</p> <h2>SYNOPSIS</h2>
<pre><code>  $cachedb = Bio::DB::FileCache-&gt;new($real_db);
  #
  # $real_db is a Bio::DB::RandomAccessI database
  #
  $seq = $cachedb-&gt;get_Seq_by_id('ROA1_HUMAN');
  #
  # $seq is a Bio::Seq object
  #
  # more control provided with named-parameter form
  $cachedb = Bio::DB::FileCache-&gt;new( -seqdb =&gt; $real_db,
                                      -file  =&gt; $path,
                                      -keep  =&gt; $flag,
                                    );</code></pre><h2>DESCRIPTION</h2>
<p>This is a disk cache system which saves the objects returned by Bio::DB::RandomAccessI on disk. The disk cache grows without limit, while the process is running, but is automatically unlinked at process termination unless the -keep flag is set.</p><p>This module requires DB_File and Storable.</p><h2>CONTACT</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $db = Bio::DB::FileCache-&gt;new(
                 -seqdb =&gt; $db,   # Bio::DB::RandomAccessI database
                 -file  =&gt; $path, # path to index file
                 -keep  =&gt; $flag, # don't unlink index file
          )
 Function: creates a new on-disk cache
 Returns : a Bio::DB::RandomAccessI database
 Args    : as above
 Throws  : &quot;Must be a randomaccess database&quot; exception
           &quot;Could not open primary index file&quot; exception
</pre>
<p>If no index file is specified, will create a temporary file in your system's temporary file directory. The name of this temporary file can be retrieved using <b>file_name()</b>.</p> <h3>get_Seq_by_id</h3>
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
</pre> <h3>seqdb</h3>
<pre> Title   : seqdb
 Usage   : $seqdb = $db-&gt;seqdb([$seqdb])
 Function: gets/sets the Bio::DB::RandomAccessI database
 Returns : a Bio::DB::RandomAccessI database
 Args    : new sequence database (optional)
 Throws  : nothing
</pre> <h3>file_name</h3>
<pre> Title   : file_name
 Usage   : $path = $db-&gt;file_name([$file_name])
 Function: gets/sets the name of the cache file
 Returns : a path
 Args    : new cache file name (optional)
 Throws  : nothing
</pre>
<p>It probably isn't useful to set the cache file name after you've opened it.</p> <h3>keep</h3>
<pre> Title   : keep
 Usage   : $keep = $db-&gt;keep([$flag])
 Function: gets/sets the value of the &quot;keep&quot; flag
 Returns : current value
 Args    : new value (optional)
 Throws  : nothing
</pre>
<p>The keep flag will cause the index file to be unlinked when the process exits. Since on some operating systems (Unix, OS/2) the unlinking occurs during the <b>new()</b> call immediately after opening the file, it probably isn't safe to change this value.</p> <h3>db</h3>
<pre> Title   : db
 Usage   : $db-&gt;db
 Function: returns tied hash to index database
 Returns : a Berkeley DB tied hashref
 Args    : none
 Throws  : nothing
</pre> <h3>flush</h3>
<pre> Title   : flush
 Usage   : $db-&gt;flush
 Function: flushes the cache
 Returns : nothing
 Args    : none
 Throws  : nothing
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by sequence version
 Returns : A Bio::Seq object
 Args    : accession.version (as a string)
 Throws  : &quot;acc.version does not exist&quot; exception
</pre>
