---
title: "Bio::DB::Flat::BinarySearch(3)"
name: "bio-db-flat-binarysearch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-flat-binarysearch/"
description: "Bio::DB::Flat::BinarySearch – BinarySearch search indexing system for sequence files"
---

<p>Bio::DB::Flat::BinarySearch – BinarySearch search indexing system for sequence files</p> <h2>SYNOPSIS</h2>
<pre><code>  TODO: SYNOPSIS NEEDED!</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used both to index sequence files and also to retrieve sequences from existing sequence files.</p>
<p>This object allows indexing of sequence files both by a primary key (say accession) and multiple secondary keys (say ids). This is different from the Bio::Index::Abstract (see Bio::Index::Abstract) which uses DBM files as storage. This module uses a binary search to retrieve sequences which is more efficient for large datasets.</p> <h3>Index creation</h3>
<pre>    my $sequencefile;  # Some fasta sequence file
</pre>
<p>Patterns have to be entered to define where the keys are to be indexed and also where the start of each record. E.g. for fasta</p>

<pre>    my $start_pattern   = '^&gt;';
    my $primary_pattern = '^&gt;(\S+)';
</pre>
<p>So the start of a record is a line starting with a &gt; and the primary key is all characters up to the first space after the &gt;</p>
<p>A string also has to be entered to defined what the primary key (primary_namespace) is called.</p>
<p>The index can now be created using</p>

<pre>    my $index = Bio::DB::Flat::BinarySearch-&gt;new(
             -directory         =&gt; &quot;/home/max/&quot;,
             -dbname            =&gt; &quot;mydb&quot;,
              -start_pattern     =&gt; $start_pattern,
              -primary_pattern   =&gt; $primary_pattern,
             -primary_namespace =&gt; &quot;ID&quot;,
              -format            =&gt; &quot;fasta&quot; );
    my @files = (&quot;file1&quot;,&quot;file2&quot;,&quot;file3&quot;);
    $index-&gt;build_index(@files);
</pre>
<p>The index is now ready to use. For large sequence files the perl way of indexing takes a *long* time and a *huge* amount of memory. For indexing things like dbEST I recommend using the DB_File indexer, BDB.</p>
<p>The formats currently supported by this module are fasta, Swissprot, and EMBL.</p> <h3>Creating indices with secondary keys</h3>
<p>Sometimes just indexing files with one id per entry is not enough. For instance you may want to retrieve sequences from swissprot using their accessions as well as their ids.</p>
<p>To be able to do this when creating your index you need to pass in a hash of secondary_patterns which have their namespaces as the keys to the hash.</p>
<p>e.g. For Indexing something like</p>
<p>ID 1433_CAEEL STANDARD; PRT; 248 AA. AC P41932; DT 01-NOV-1995 (Rel. 32, Created) DT 01-NOV-1995 (Rel. 32, Last sequence update) DT 15-DEC-1998 (Rel. 37, Last annotation update) DE 14-3-3-LIKE PROTEIN 1. GN FTT-1 OR M117.2. OS Caenorhabditis elegans. OC Eukaryota; Metazoa; Nematoda; Chromadorea; Rhabditida; Rhabditoidea; OC Rhabditidae; Peloderinae; Caenorhabditis. OX NCBI_TaxID=6239; RN [1]</p>
<p>where we want to index the accession (P41932) as the primary key and the id (1433_CAEEL) as the secondary id. The index is created as follows</p>

<pre>    my %secondary_patterns;
    my $start_pattern   = '^ID   (\S+)';
    my $primary_pattern = '^AC   (\S+)\;';
    $secondary_patterns{&quot;ID&quot;} = '^ID   (\S+)';
    my $index = Bio::DB::Flat::BinarySearch-&gt;new(
                -directory          =&gt; $index_directory,
                  -dbname             =&gt; &quot;ppp&quot;,
                  -write_flag         =&gt; 1,
                -verbose            =&gt; 1,
                -start_pattern      =&gt; $start_pattern,
                -primary_pattern    =&gt; $primary_pattern,
                -primary_namespace  =&gt; 'AC',
                -secondary_patterns =&gt; \%secondary_patterns);
    $index-&gt;build_index($seqfile);
</pre>
<p>Of course having secondary indices makes indexing slower and use more memory.</p> <h3>Index reading</h3>
<p>To fetch sequences using an existing index first of all create your sequence object</p>

<pre>    my $index = Bio::DB::Flat::BinarySearch-&gt;new(
                  -directory =&gt; $index_directory);
</pre>
<p>Now you can happily fetch sequences either by the primary key or by the secondary keys.</p>

<pre>    my $entry = $index-&gt;get_entry_by_id('HBA_HUMAN');
</pre>
<p>This returns just a string containing the whole entry. This is useful is you just want to print the sequence to screen or write it to a file.</p>
<p>Other ways of getting sequences are</p>

<pre>    my $fh = $index-&gt;get_stream_by_id('HBA_HUMAN');
</pre>
<p>This can then be passed to a seqio object for output or converting into objects.</p>

<pre>    my $seq = Bio::SeqIO-&gt;new(-fh     =&gt; $fh,
                                -format =&gt; 'fasta');
</pre>
<p>The last way is to retrieve a sequence directly. This is the slowest way of extracting as the sequence objects need to be made.</p>

<pre>    my $seq = $index-&gt;get_Seq_by_id('HBA_HUMAN');
</pre>
<p>To access the secondary indices the secondary namespace needs to be known</p>

<pre>    $index-&gt;secondary_namespaces(&quot;ID&quot;);
</pre>
<p>Then the following call can be used</p>

<pre>    my $seq   = $index-&gt;get_Seq_by_secondary('ID','1433_CAEEL');
</pre>
<p>These calls are not yet implemented</p>

<pre>    my $fh    = $index-&gt;get_stream_by_secondary('ID','1433_CAEEL');
    my $entry = $index-&gt;get_entry_by_secondary('ID','1433_CAEEL');
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Michele Clamp</h2>
<p>Email - michele@sanger.ac.uk</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with an &quot;_&quot; (underscore).</p> <h3>new</h3>
<pre> Title   : new
 Usage   : For reading
             my $index = Bio::DB::Flat::BinarySearch-&gt;new(
                     -directory =&gt; '/Users/michele/indices/dbest',
             -dbname    =&gt; 'mydb',
                     -format    =&gt; 'fasta');
           For writing
             my %secondary_patterns = {&quot;ACC&quot; =&gt; &quot;^&gt;\\S+ +(\\S+)&quot;}
             my $index = Bio::DB::Flat::BinarySearch-&gt;new(
             -directory          =&gt; '/Users/michele/indices',
                     -dbname             =&gt; 'mydb',
             -primary_pattern    =&gt; &quot;^&gt;(\\S+)&quot;,
                     -secondary_patterns =&gt; \%secondary_patterns,
             -primary_namespace  =&gt; &quot;ID&quot;);
             my @files = ('file1','file2','file3');
             $index-&gt;build_index(@files);
 Function: create a new Bio::DB::Flat::BinarySearch object
 Returns : new Bio::DB::Flat::BinarySearch
 Args    : -directory          Root directory for index files
           -dbname             Name of subdirectory containing indices
                               for named database
           -write_flag         Allow building index
           -primary_pattern    Regexp defining the primary id
           -secondary_patterns A hash ref containing the secondary
                               patterns with the namespaces as keys
           -primary_namespace  A string defining what the primary key
                               is
 Status  : Public
</pre> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $obj-&gt;get_Seq_by_id($newval)
 Function:
 Example :
 Returns : value of get_Seq_by_id
 Args    : newvalue (optional)
</pre> <h3>get_entry_by_id</h3>
<pre> Title   : get_entry_by_id
 Usage   : $obj-&gt;get_entry_by_id($newval)
 Function: Get a Bio::SeqI object for a unique ID
 Returns : Bio::SeqI
 Args    : string
</pre> <h3>get_stream_by_id</h3>
<pre> Title   : get_stream_by_id
 Usage   : $obj-&gt;get_stream_by_id($id)
 Function: Gets a Sequence stream for an id
 Returns : Bio::SeqIO stream
 Args    : Id to lookup by
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $obj-&gt;get_Seq_by_acc($acc)
 Function: Gets a Bio::SeqI object by accession number
 Returns : Bio::SeqI object
 Args    : string representing accession number
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $obj-&gt;get_Seq_by_version($version)
 Function: Gets a Bio::SeqI object by accession.version number
 Returns : Bio::SeqI object
 Args    : string representing accession.version number
</pre> <h3>get_Seq_by_secondary</h3>
<pre> Title   : get_Seq_by_secondary
 Usage   : $obj-&gt;get_Seq_by_secondary($namespace,$acc)
 Function: Gets a Bio::SeqI object looking up secondary accessions
 Returns : Bio::SeqI object
 Args    : namespace name to check secondary namespace and an id
</pre> <h3>read_header</h3>
<pre> Title   : read_header
 Usage   : $obj-&gt;read_header($fhl)
 Function: Reads the header from the db file
 Returns : width of a record
 Args    : filehandle
</pre> <h3>read_record</h3>
<pre> Title   : read_record
 Usage   : $obj-&gt;read_record($fh,$pos,$len)
 Function: Reads a record from a filehandle
 Returns : String
 Args    : filehandle, offset, and length
</pre> <h3>get_all_primary_ids</h3>
<pre> Title   : get_all_primary_ids
 Usage   : @ids = $seqdb-&gt;get_all_primary_ids()
 Function: gives an array of all the primary_ids of the
           sequence objects in the database.
 Returns : an array of strings
 Args    : none
</pre> <h3>find_entry</h3>
<pre> Title   : find_entry
 Usage   : $obj-&gt;find_entry($fh,$start,$end,$id,$recsize)
 Function: Extract an entry based on the start,end,id and record size
 Returns : string
 Args    : filehandle, start, end, id, recordsize
</pre> <h3>build_index</h3>
<pre> Title   : build_index
 Usage   : $obj-&gt;build_index(@files)
 Function: Build the index based on a set of files
 Returns : count of the number of entries
 Args    : List of filenames
</pre> <h3>_index_file</h3>
<pre> Title   : _index_file
 Usage   : $obj-&gt;_index_file($newval)
 Function:
 Example :
 Returns : value of _index_file
 Args    : newvalue (optional)
</pre> <h3>write_primary_index</h3>
<pre> Title   : write_primary_index
 Usage   : $obj-&gt;write_primary_index($newval)
 Function:
 Example :
 Returns : value of write_primary_index
 Args    : newvalue (optional)
</pre> <h3>write_secondary_indices</h3>
<pre> Title   : write_secondary_indices
 Usage   : $obj-&gt;write_secondary_indices($newval)
 Function:
 Example :
 Returns : value of write_secondary_indices
 Args    : newvalue (optional)
</pre> <h3>new_secondary_filehandle</h3>
<pre> Title   : new_secondary_filehandle
 Usage   : $obj-&gt;new_secondary_filehandle($newval)
 Function:
 Example :
 Returns : value of new_secondary_filehandle
 Args    : newvalue (optional)
</pre> <h3>open_secondary_index</h3>
<pre> Title   : open_secondary_index
 Usage   : $obj-&gt;open_secondary_index($newval)
 Function:
 Example :
 Returns : value of open_secondary_index
 Args    : newvalue (optional)
</pre> <h3>_add_id_position</h3>
<pre> Title   : _add_id_position
 Usage   : $obj-&gt;_add_id_position($newval)
 Function:
 Example :
 Returns : value of _add_id_position
 Args    : newvalue (optional)
</pre> <h3>make_config_file</h3>
<pre> Title   : make_config_file
 Usage   : $obj-&gt;make_config_file($newval)
 Function:
 Example :
 Returns : value of make_config_file
 Args    : newvalue (optional)
</pre> <h3>read_config_file</h3>
<pre> Title   : read_config_file
 Usage   : $obj-&gt;read_config_file($newval)
 Function:
 Example :
 Returns : value of read_config_file
 Args    : newvalue (optional)
</pre> <h3>get_fileid_by_filename</h3>
<pre> Title   : get_fileid_by_filename
 Usage   : $obj-&gt;get_fileid_by_filename($newval)
 Function:
 Example :
 Returns : value of get_fileid_by_filename
 Args    : newvalue (optional)
</pre> <h3>get_filehandle_by_fileid</h3>
<pre> Title   : get_filehandle_by_fileid
 Usage   : $obj-&gt;get_filehandle_by_fileid($newval)
 Function:
 Example :
 Returns : value of get_filehandle_by_fileid
 Args    : newvalue (optional)
</pre> <h3>primary_index_file</h3>
<pre> Title   : primary_index_file
 Usage   : $obj-&gt;primary_index_file($newval)
 Function:
 Example :
 Returns : value of primary_index_file
 Args    : newvalue (optional)
</pre> <h3>primary_index_filehandle</h3>
<pre> Title   : primary_index_filehandle
 Usage   : $obj-&gt;primary_index_filehandle($newval)
 Function:
 Example :
 Returns : value of primary_index_filehandle
 Args    : newvalue (optional)
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $obj-&gt;format($newval)
 Function:
 Example :
 Returns : value of format
 Args    : newvalue (optional)
</pre> <h3>write_flag</h3>
<pre> Title   : write_flag
 Usage   : $obj-&gt;write_flag($newval)
 Function:
 Example :
 Returns : value of write_flag
 Args    : newvalue (optional)
</pre> <h3>dbname</h3>
<pre> Title   : dbname
 Usage   : $obj-&gt;dbname($newval)
 Function: get/set database name
 Example :
 Returns : value of dbname
 Args    : newvalue (optional)
</pre> <h3>index_directory</h3>
<pre> Title   : index_directory
 Usage   : $obj-&gt;index_directory($newval)
 Function:
 Example :
 Returns : value of index_directory
 Args    : newvalue (optional)
</pre> <h3>record_size</h3>
<pre> Title   : record_size
 Usage   : $obj-&gt;record_size($newval)
 Function:
 Example :
 Returns : value of record_size
 Args    : newvalue (optional)
</pre> <h3>primary_namespace</h3>
<pre> Title   : primary_namespace
 Usage   : $obj-&gt;primary_namespace($newval)
 Function:
 Example :
 Returns : value of primary_namespace
 Args    : newvalue (optional)
</pre> <h3>index_type</h3>
<pre> Title   : index_type
 Usage   : $obj-&gt;index_type($newval)
 Function:
 Example :
 Returns : value of index_type
 Args    : newvalue (optional)
</pre> <h3>index_version</h3>
<pre> Title   : index_version
 Usage   : $obj-&gt;index_version($newval)
 Function:
 Example :
 Returns : value of index_version
 Args    : newvalue (optional)
</pre> <h3>primary_pattern</h3>
<pre> Title   : primary_pattern
 Usage   : $obj-&gt;primary_pattern($newval)
 Function:
 Example :
 Returns : value of primary_pattern
 Args    : newvalue (optional)
</pre> <h3>start_pattern</h3>
<pre> Title   : start_pattern
 Usage   : $obj-&gt;start_pattern($newval)
 Function:
 Example :
 Returns : value of start_pattern
 Args    : newvalue (optional)
</pre> <h3>secondary_patterns</h3>
<pre> Title   : secondary_patterns
 Usage   : $obj-&gt;secondary_patterns($newval)
 Function:
 Example :
 Returns : value of secondary_patterns
 Args    : newvalue (optional)
</pre> <h3>secondary_namespaces</h3>
<pre> Title   : secondary_namespaces
 Usage   : $obj-&gt;secondary_namespaces($newval)
 Function:
 Example :
 Returns : value of secondary_namespaces
 Args    : newvalue (optional)
</pre>
