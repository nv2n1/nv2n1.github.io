---
title: "Bio::Index::Blast(3)"
name: "bio-index-blast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-index-blast/"
description: "Bio::Index::Blast – Indexes Blast reports and supports retrieval based on query accession(s)"
---

<p>Bio::Index::Blast – Indexes Blast reports and supports retrieval based on query accession(s)</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Bio::Index::Blast;
  my ($indexfile,$file1,$file2,$query);
  my $index = Bio::Index::Blast-&gt;new(-filename =&gt; $indexfile,
                                                         -write_flag =&gt; 1);
  $index-&gt;make_index($file1,$file2);
  my $fh = $index-&gt;get_stream($query);
  my $blast_report = Bio::SearchIO-&gt;new(-noclose =&gt; 1,
                                        -format  =&gt; 'blast',
                                        -fh      =&gt; $fh);
  my $result = $blast_report-&gt;next_result;
  print $result-&gt;algorithm, "\n";
  my $hit = $result-&gt;next_hit;
  print $hit-&gt;description, "\n";
  my $hsp = $hit-&gt;next_hsp;
  print $hsp-&gt;bits, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object allows one to build an index on a blast file (or files) and provide quick access to the blast report for that accession.</p>
<p>This also allows for ID parsing using a callback:</p>

<pre>   $inx-&gt;id_parser(\&amp;get_id);
   # make the index
   $inx-&gt;make_index($file_name);
   # here is where the retrieval key is specified
   sub get_id {
      my $line = shift;
      $line =~ /^gi\|(\d+)/;
      $1;
   }
</pre>
<p>The indexer is capable of indexing based on multiple IDs passed back from the callback; this is assuming of course all IDs are unique.</p>
<p>Note: for best results 'use strict'.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre>  Usage   : $index = Bio::Index::Abstract-&gt;new(
                -filename    =&gt; $dbm_file,
                -write_flag  =&gt; 0,
                -dbm_package =&gt; 'DB_File',
                -verbose     =&gt; 0);
  Function: Returns a new index object.  If filename is
            specified, then open_dbm() is immediately called.
            Bio::Index::Abstract-&gt;new() will usually be called
            directly only when opening an existing index.
  Returns : A new index object
  Args    : -filename    The name of the dbm index file.
            -write_flag  TRUE if write access to the dbm file is
                         needed.
            -dbm_package The Perl dbm module to use for the
                         index.
            -verbose     Print debugging output to STDERR if
                         TRUE.
</pre> <h3>Bio::Index::Blast implemented methods</h3> <h3>fetch_report</h3>
<pre> Title   : fetch_report
 Usage   : my $blastreport = $idx-&gt;fetch_report($id);
 Function: Returns a Bio::SearchIO report object
           for a specific blast report
 Returns : Bio::SearchIO
 Args    : valid id
</pre> <h3>fetch_result</h3>
<pre> Title   : fetch_result
 Usage   : my $blastreport = $idx-&gt;fetch_result($id);
 Function: Returns a Bio::SearchIO report object
           for a specific blast report
 Returns : Bio::SearchIO
 Args    : valid id
 Note    : alias of fetch_report()
</pre> <h3>Require methods from Bio::Index::Abstract</h3> <h3>_index_file</h3>
<pre>  Title   : _index_file
  Usage   : $index-&gt;_index_file( $file_name, $i )
  Function: Specialist function to index BLAST report file(s).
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
            parser for different flavours of blast dbs.
            Returns \&amp;default_id_parser (see below) if not
            set. If you supply your own id_parser
            subroutine, then it should expect a fasta
            description line.  An entry will be added to
            the index for each string in the list returned.
  Example : $index-&gt;id_parser( \&amp;my_id_parser )
  Returns : ref to CODE if called without arguments
  Args    : CODE
</pre> <h3>default_id_parser</h3>
<pre>  Title   : default_id_parser
  Usage   : $id = default_id_parser( $header )
  Function: The default Blast Query ID parser for Bio::Index::Blast.pm
            Returns $1 from applying the regexp /^&gt;\s*(\S+)/
            to $header.
  Returns : ID string
  Args    : a header line string
</pre> <h3>blast_parser_type</h3>
<pre>  Title   : blast_parser_type
  Usage   : $index-&gt;blast_parser_type() # returns
  Function: Get/Set SearchIO-based text (-m0) BLAST parser. Only values in
            local %VALID_PARSERS hash allowed.
  Returns : String
  Args    : [optional]
  Note    : This only allows simple text-based parsing options; tabular, XML,
            or others are not supported (see Bio::Index::BlastTable for tab
            output).
</pre> <h3>Bio::Index::Abstract methods</h3> <h3>filename</h3>
<pre> Title   : filename
 Usage   : $value = $self-&gt;filename();
           $self-&gt;filename($value);
 Function: Gets or sets the name of the dbm index file.
 Returns : The current value of filename
 Args    : Value of filename if setting, or none if
           getting the value.
</pre> <h3>write_flag</h3>
<pre> Title   : write_flag
 Usage   : $value = $self-&gt;write_flag();
           $self-&gt;write_flag($value);
 Function: Gets or sets the value of write_flag, which
           is whether the dbm file should be opened with
           write access.
 Returns : The current value of write_flag (default 0)
 Args    : Value of write_flag if setting, or none if
           getting the value.
</pre> <h3>dbm_package</h3>
<pre> Usage   : $value = $self-&gt;dbm_package();
           $self-&gt;dbm_package($value);
 Function: Gets or sets the name of the Perl dbm module used.
           If the value is unset, then it returns the value of
           the package variable $USE_DBM_TYPE or if that is
           unset, then it chooses the best available dbm type,
           choosing 'DB_File' in preference to 'SDBM_File'.
           Bio::Abstract::Index may work with other dbm file
           types.
 Returns : The current value of dbm_package
 Args    : Value of dbm_package if setting, or none if
           getting the value.
</pre> <h3>get_stream</h3>
<pre> Title   : get_stream
 Usage   : $stream = $index-&gt;get_stream( $id );
 Function: Returns a file handle with the file pointer
           at the approprite place
           This provides for a way to get the actual
           file contents and not an object
           WARNING: you must parse the record deliminter
           *yourself*. Abstract won't do this for you
           So this code
           $fh = $index-&gt;get_stream($myid);
           while( &lt;$fh&gt; ) {
              # do something
           }
           will parse the entire file if you do not put in
           a last statement in, like
           while( &lt;$fh&gt; ) {
              /^\/\// &amp;&amp; last; # end of record
              # do something
           }
 Returns : A filehandle object
 Args    : string represents the accession number
 Notes   : This method should not be used without forethought
</pre> <h3>open_dbm</h3>
<pre>  Usage   : $index-&gt;open_dbm()
  Function: Opens the dbm file associated with the index
            object.  Write access is only given if explicitly
            asked for by calling new(-write =&gt; 1) or having set
            the write_flag(1) on the index object.  The type of
            dbm file opened is that returned by dbm_package().
            The name of the file to be is opened is obtained by
            calling the filename() method.
  Example : $index-&gt;_open_dbm()
  Returns : 1 on success
</pre> <h3>_version</h3>
<pre>  Title   : _version
  Usage   : $type = $index-&gt;_version()
  Function: Returns a string which identifes the version of an
            index module.  Used to permanently identify an index
            file as having been created by a particular version
            of the index module.  Must be provided by the sub class
  Example :
  Returns :
  Args    : none
</pre> <h3>_filename</h3>
<pre>  Title   : _filename
  Usage   : $index-&gt;_filename( FILE INT )
  Function: Indexes the file
  Example :
  Returns :
  Args    :
</pre> <h3>_file_handle</h3>
<pre>  Title   : _file_handle
  Usage   : $fh = $index-&gt;_file_handle( INT )
  Function: Returns an open filehandle for the file
            index INT.  On opening a new filehandle it
            caches it in the @{$index-&gt;_filehandle} array.
            If the requested filehandle is already open,
            it simply returns it from the array.
  Example : $fist_file_indexed = $index-&gt;_file_handle( 0 );
  Returns : ref to a filehandle
  Args    : INT
</pre> <h3>_file_count</h3>
<pre>  Title   : _file_count
  Usage   : $index-&gt;_file_count( INT )
  Function: Used by the index building sub in a sub class to
            track the number of files indexed.  Sets or gets
            the number of files indexed when called with or
            without an argument.
  Example :
  Returns : INT
  Args    : INT
</pre> <h3>add_record</h3>
<pre>  Title   : add_record
  Usage   : $index-&gt;add_record( $id, @stuff );
  Function: Calls pack_record on @stuff, and adds the result
            of pack_record to the index database under key $id.
            If $id is a reference to an array, then a new entry
            is added under a key corresponding to each element
            of the array.
  Example : $index-&gt;add_record( $id, $fileNumber, $begin, $end )
  Returns : TRUE on success or FALSE on failure
  Args    : ID LIST
</pre> <h3>pack_record</h3>
<pre>  Title   : pack_record
  Usage   : $packed_string = $index-&gt;pack_record( LIST )
  Function: Packs an array of scalars into a single string
            joined by ASCII 034 (which is unlikely to be used
            in any of the strings), and returns it.
  Example : $packed_string = $index-&gt;pack_record( $fileNumber, $begin, $end )
  Returns : STRING or undef
  Args    : LIST
</pre> <h3>unpack_record</h3>
<pre>  Title   : unpack_record
  Usage   : $index-&gt;unpack_record( STRING )
  Function: Splits the sting provided into an array,
            splitting on ASCII 034.
  Example : ( $fileNumber, $begin, $end ) = $index-&gt;unpack_record( $self-&gt;db-&gt;{$id} )
  Returns : A 3 element ARRAY
  Args    : STRING containing ASCII 034
</pre> <h3>DESTROY</h3>
<pre> Title   : DESTROY
 Usage   : Called automatically when index goes out of scope
 Function: Closes connection to database and handles to
           sequence files
 Returns : NEVER
 Args    : NONE
</pre>
