---
title: "Bio::Index::Qual(3)"
name: "bio-index-qual"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-index-qual/"
description: "Bio::Index::Qual – Interface for indexing (multiple) fasta qual files"
---

<p>Bio::Index::Qual – Interface for indexing (multiple) fasta qual files</p> <h2>SYNOPSIS</h2>
<pre><code>    # Complete code for making an index for several
    # qual files
    use Bio::Index::Qual;
    use strict;
    my $Index_File_Name = shift;
    my $inx = Bio::Index::Qual-&gt;new(
        '-filename' =&gt; $Index_File_Name,
        '-write_flag' =&gt; 1);
    $inx-&gt;make_index(@ARGV);
    # Print out several sequences present in the index
    # in Qual format
    use Bio::Index::Qual;
    use strict;
    my $Index_File_Name = shift;
    my $inx = Bio::Index::Qual-&gt;new('-filename' =&gt; $Index_File_Name);
    my $out = Bio::SeqIO-&gt;new('-format' =&gt; 'qual','-fh' =&gt; \*STDOUT);
    foreach my $id (@ARGV) {
        my $seq = $inx-&gt;fetch($id); # Returns Bio::Seq object
        $out-&gt;write_seq($seq);
    }
    # or, alternatively
    my $id;
    my $seq = $inx-&gt;get_Seq_by_id($id); #identical to fetch</code></pre><h2>DESCRIPTION</h2>
<p>Inherits functions for managing dbm files from Bio::Index::Abstract.pm, and provides the basic funtionality for indexing qual files, and retrieving the sequence from them. For best results 'use strict'.</p>
<p>Bio::Index::Qual supports the Bio::DB::BioSeqI interface, meaning it can be used as a Sequence database for other parts of bioperl</p>
<p>Additional example code is available in scripts/index.</p>
<p>Note that by default the key for the sequence will be the first continuous string after the '&gt;' in the qual header. If you want to use a specific substring of the qual header you must use the <b>id_parser()</b> method.</p>
<p>You can also set or customize the unique key used to retrieve by writing your own function and calling the <b>id_parser()</b> method. For example:</p>

<pre>   $inx-&gt;id_parser(\&amp;get_id);
   # make the index
   $inx-&gt;make_index($file_name);
   # here is where the retrieval key is specified
   sub get_id {
      my $line = shift;
      $line =~ /^(\d+)/;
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
</pre> <h2>AUTHOR - James Gilbert, Mark Johnson</h2>
<p>Email - jgrg@sanger.ac.uk, johnsonm-at-gmail-dot-com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_file_format</h3>
<pre> Title   : _file_format
 Function: The file format for this package, which is needed
           by the SeqIO system when reading the sequence.
 Returns : 'qual'
</pre> <h3>_index_file</h3>
<pre>  Title   : _index_file
  Usage   : $index-&gt;_index_file( $file_name, $i )
  Function: Specialist function to index QUAL format files.
            Is provided with a filename and an integer
            by make_index in its SUPER class.
  Example : 
  Returns : 
  Args    :
</pre> <h3>id_parser</h3>
<pre>  Title   : id_parser
  Usage   : $index-&gt;id_parser( CODE )
  Function: Stores or returns the code used by record_id to
            parse the ID for record from a string.  Useful
            for (for instance) specifying a different
            parser for different flavours of Qual file. 
            Returns \&amp;default_id_parser (see below) if not
            set. If you supply your own id_parser
            subroutine, then it should expect a qual
            description line.  An entry will be added to
            the index for each string in the list returned.
  Example : $index-&gt;id_parser( \&amp;my_id_parser )
  Returns : ref to CODE if called without arguments
  Args    : CODE
</pre> <h3>default_id_parser</h3>
<pre>  Title   : default_id_parser
  Usage   : $id = default_id_parser( $header )
  Function: The default Qual ID parser for Qual.pm
            Returns $1 from applying the regexp /^&gt;\s*(\S+)/
            to $header.
  Returns : ID string
  Args    : a qual header line string
</pre>
