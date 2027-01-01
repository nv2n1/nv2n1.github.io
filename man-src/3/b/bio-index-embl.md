---
title: "Bio::Index::EMBL(3)"
name: "bio-index-embl"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-index-embl/"
description: "Bio::Index::EMBL – Interface for indexing (multiple) EMBL/Swissprot .dat files (i.e. flat file EMBL/Swissprot format)."
---

<p>Bio::Index::EMBL – Interface for indexing (multiple) EMBL/Swissprot .dat files (i.e. flat file EMBL/Swissprot format).</p> <h2>SYNOPSIS</h2>
<pre><code>    # Complete code for making an index for several
    # EMBL files
    use Bio::Index::EMBL;
    use strict;
    my $Index_File_Name = shift;
    my $inx = Bio::Index::EMBL-&gt;new(-filename =&gt; $Index_File_Name,
                                    -write_flag =&gt; 'WRITE');
    $inx-&gt;make_index(@ARGV);
    # Print out several sequences present in the index
    # in Fasta format
    use Bio::Index::EMBL;
    use strict;
    my $Index_File_Name = shift;
    my $inx = Bio::Index::EMBL-&gt;new(-filename =&gt; $Index_File_Name);
    my $out = Bio::SeqIO-&gt;new(-format =&gt; 'Fasta',-fh =&gt; \*STDOUT);
    foreach my $id (@ARGV) {
        my $seq = $inx-&gt;fetch($id); # Returns Bio::Seq object
        $out-&gt;write_seq($seq);
    }
    # alternatively
    my ($id, $acc);
    my $seq1 = $inx-&gt;get_Seq_by_id($id);
    my $seq2 = $inx-&gt;get_Seq_by_acc($acc);</code></pre><h2>DESCRIPTION</h2>
<p>Inherits functions for managing dbm files from Bio::Index::Abstract.pm, and provides the basic funtionality for indexing EMBL files, and retrieving the sequence from them. Heavily snaffled from James Gilbert and his Fasta system. Note: for best results 'use strict'.</p>
<p>The keys are the identifiers in the ID and AC lines.</p> <h2>FEED_BACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email - birney@sanger.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_index_file</h3>
<pre>  Title   : _index_file
  Usage   : $index-&gt;_index_file( $file_name, $i )
  Function: Specialist function to index EMBL format files.
            Is provided with a filename and an integer
            by make_index in its SUPER class.
  Example : 
  Returns : 
  Args    :
</pre> <h3>_file_format</h3>
<pre> Title   : _file_format
 Usage   : Internal function for indexing system
 Function: Provides file format for this database
 Example :
 Returns : 
 Args    :
</pre>
