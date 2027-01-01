---
title: "Bio::Index::Swissprot(3)"
name: "bio-index-swissprot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-index-swissprot/"
description: "Bio::Index::Swissprot – Interface for indexing one or more Swissprot files."
---

<p>Bio::Index::Swissprot – Interface for indexing one or more Swissprot files.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Make an index for one or more Swissprot files:
    use Bio::Index::Swissprot;
    use strict;
    my $index_file_name = shift;
    my $inx = Bio::Index::Swissprot-&gt;new(
        -filename =&gt; $index_file_name,
        -write_flag =&gt; 1);
    $inx-&gt;make_index(@ARGV);
  # Print out several sequences present in the index in Genbank
  # format:
    use Bio::Index::Swissprot;
    use Bio::SeqIO;
    use strict;
    my $out = Bio::SeqIO-&gt;new( -format =&gt; 'genbank',
                               -fh =&gt; \*STDOUT );
    my $index_file_name = shift;
    my $inx = Bio::Index::Swissprot-&gt;new(-filename =&gt; $index_file_name);
    foreach my $id (@ARGV) {
        my $seq = $inx-&gt;fetch($id); # Returns a Bio::Seq object
        $out-&gt;write_seq($seq);
    }
    # alternatively
    my ($id, $acc);
    my $seq1 = $inx-&gt;get_Seq_by_id($id);
    my $seq2 = $inx-&gt;get_Seq_by_acc($acc);</code></pre><h2>DESCRIPTION</h2>
<p>By default the index that is created uses the AC and ID identifiers as keys. This module inherits functions for managing dbm files from Bio::Index::Abstract.pm, and provides the basic functionality for indexing Swissprot files and retrieving Sequence objects from them. For best results 'use strict'.</p>
<p>You can also set or customize the unique key used to retrieve by writing your own function and calling the <b>id_parser()</b> method. For example:</p>

<pre>   $inx-&gt;id_parser(\&amp;get_id);
   # make the index
   $inx-&gt;make_index($index_file_name);
   # here is where the retrieval key is specified
   sub get_id {
      my $line = shift;
      $line =~ /^KW\s+([A-Z]+)/i;
      $1;
   }
</pre> <h2>FEED_BACK</h2> <h3>Mailing Lists</h3>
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
<p>Also lorenz@ist.org, bosborne at alum.mit.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_index_file</h3>
<pre>  Title   : _index_file
  Usage   : $index-&gt;_index_file( $file_name, $i )
  Function: Specialist function to index Swissprot format files.
            Is provided with a filename and an integer
            by make_index in its SUPER class.
  Example : 
  Returns : 
  Args    :
</pre> <h3>id_parser</h3>
<pre>  Title   : id_parser
  Usage   : $index-&gt;id_parser( CODE )
  Function: Stores or returns the code used by record_id to
            parse the ID for record from a string.
            Returns \&amp;default_id_parser (see below) if not
            set. An entry will be added to
            the index for each string in the list returned.
  Example : $index-&gt;id_parser( \&amp;my_id_parser )
  Returns : ref to CODE if called without arguments
  Args    : CODE
</pre> <h3>default_id_parser</h3>
<pre>  Title   : default_id_parser
  Usage   : $id = default_id_parser( $line )
  Function: The default parser for Swissprot.pm
            Returns $1 from applying the regexp /^ID\s*(\S+)/
            or /^AC\s+([A-Z0-9]+)/ to the current line.
  Returns : ID string
  Args    : a line string
</pre> <h3>_file_format</h3>
<pre> Title   : _file_format
 Usage   : Internal function for indexing system
 Function: Provides file format for this database
 Example :
 Returns :
 Args    :
</pre>
