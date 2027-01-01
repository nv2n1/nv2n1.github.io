---
title: "Bio::Index::SwissPfam(3)"
name: "bio-index-swisspfam"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-index-swisspfam/"
description: "Bio::Index::SwissPfam – Interface for indexing swisspfam files"
---

<p>Bio::Index::SwissPfam – Interface for indexing swisspfam files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Index::SwissPfam;
    use strict;
    my $Index_File_Name = shift;
    my $inx = Bio::Index::SwissPfam-&gt;new('-filename' =&gt; $Index_File_Name, 
                                         '-write_flag' =&gt; 'WRITE');
    $inx-&gt;make_index(@ARGV);
    use Bio::Index::SwissPfam;
    use strict;
    my $Index_File_Name = shift;
    my $inx = Bio::Index::SwissPfam-&gt;new('-filename' =&gt; $Index_File_Name);
    foreach my $id (@ARGV) {
        my $seq = $inx-&gt;fetch($id); # Returns stream
             while( &lt;$seq&gt; ) {
                 if(/^&gt;/) {
                       print;
                          last;
                 }
             }
    }</code></pre><h2>DESCRIPTION</h2>
<p>SwissPfam is one of the flat files released with Pfam. This modules provides a way of indexing this module.</p>
<p>Inherits functions for managing dbm files from Bio::Index::Abstract.pm, and provides the basic funtionality for indexing SwissPfam files. Only retrieves FileStreams at the moment. Once we have something better (ie, an object!), will use that. Heavily snaffled from Index::Fasta system of James Gilbert. Note: for best results 'use strict'.</p> <h2>FEED_BACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre>  <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_index_file</h3>
<pre>  Title   : _index_file
  Usage   : $index-&gt;_index_file( $file_name, $i )
  Function: Specialist function to index swisspfam format files.
            Is provided with a filename and an integer
            by make_index in its SUPER class.
  Example :
  Returns :
  Args    :
</pre> <h3>fetch</h3>
<pre>  Title   : fetch
  Usage   : $index-&gt;fetch( $id )
  Function: Returns a Bio::Seq object from the index
  Example : $seq = $index-&gt;fetch( 'dJ67B12' )
  Returns : Bio::Seq object
  Args    : ID
</pre>
