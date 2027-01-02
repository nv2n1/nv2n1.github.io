---
title: "Bio::DB::GenBank(3)"
name: "bio-db-genbank"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-genbank/"
description: "Bio::DB::GenBank – Database object interface to GenBank"
---

<p>Bio::DB::GenBank – Database object interface to GenBank</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::DB::GenBank;
    $gb = Bio::DB::GenBank-&gt;new();
    $seq = $gb-&gt;get_Seq_by_id('J00522'); # Unique ID, *not always the LOCUS ID*
    # or ...
    $seq = $gb-&gt;get_Seq_by_acc('J00522'); # Accession Number
    $seq = $gb-&gt;get_Seq_by_version('J00522.1'); # Accession.version
    $seq = $gb-&gt;get_Seq_by_gi('405830'); # GI Number
    # get a stream via a query string
    my $query = Bio::DB::Query::GenBank-&gt;new
        (-query   =&gt;'Oryza sativa[Organism] AND EST',
         -reldate =&gt; '30',
         -db      =&gt; 'nucleotide');
    my $seqio = $gb-&gt;get_Stream_by_query($query);
    while( my $seq =  $seqio-&gt;next_seq ) {
      print "seq length is ", $seq-&gt;length,"\n";
    }
    # or ... best when downloading very large files, prevents
    # keeping all of the file in memory
    # also don't want features, just sequence so let's save bandwidth
    # and request Fasta sequence
    $gb = Bio::DB::GenBank-&gt;new(-retrievaltype =&gt; 'tempfile' ,
                                              -format =&gt; 'Fasta');
    my $seqio = $gb-&gt;get_Stream_by_acc(['AC013798', 'AC021953'] );
    while( my $clone =  $seqio-&gt;next_seq ) {
      print "cloneid is ", $clone-&gt;display_id, " ",
             $clone-&gt;accession_number, "\n";
    }
    # note that get_Stream_by_version is not implemented
    # don't want the entire sequence or more options
    my $gb = Bio::DB::GenBank-&gt;new(-format     =&gt; 'Fasta',
                                   -seq_start  =&gt; 100,
                                   -seq_stop   =&gt; 200,
                                   -strand     =&gt; 1,
                                   -complexity =&gt; 4);
    my $seqi = $gb-&gt;get_Stream_by_query($query);</code></pre><h2>DESCRIPTION</h2>
<p>Allows the dynamic retrieval of Bio::Seq sequence objects from the GenBank database at NCBI, via an Entrez query.</p>
<p>WARNING: Please do <b>NOT</b> spam the Entrez web server with multiple requests. NCBI offers Batch Entrez for this purpose.</p>
<p>Note that when querying for GenBank accessions starting with 'NT_' you will need to call $gb-&gt;request_format('fasta') beforehand, because in GenBank format (the default) the sequence part will be left out (the reason is that NT contigs are rather annotation with references to clones).</p>
<p>Some work has been done to automatically detect and retrieve whole NT_ clones when the data is in that format (NCBI RefSeq clones). The former behavior prior to bioperl 1.6 was to retrieve these from EBI, but now these are retrieved directly from NCBI. The older behavior can be regained by setting the 'redirect_refseq' flag to a value evaluating to TRUE.</p> <h3>Running</h3>
<p>Alternate methods are described at &lt;https://www.ncbi.nlm.nih.gov/books/NBK25499/#chapter4.EFetch&gt;</p>
<p>NOTE: strand should be 1 for plus or 2 for minus.</p>
<p>Complexity: gi is often a part of a biological blob, containing other gis</p>
<p>complexity regulates the display: <br/> 0 - get the whole blob <br/> 1 - get the bioseq for gi of interest (default in Entrez) <br/> 2 - get the minimal bioseq-set containing the gi of interest <br/> 3 - get the minimal nuc-prot containing the gi of interest <br/> 4 - get the minimal pub-set containing the gi of interest</p>
<p>'seq_start' and 'seq_stop' will not work when setting complexity to any value other than 1. 'strand' works for any setting other than a complexity of 0 (whole glob); when you try this with a GenBank return format nothing happens, whereas using FASTA works but causes display problems with the other sequences in the glob. As Tao Tao says from NCBI, &quot;Better left it out or set it to 1.&quot;</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Aaron Mackey, Jason Stajich</h2>
<p>Email amackey@virginia.edu Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $gb = Bio::DB::GenBank-&gt;new(@options)
 Function: Creates a new genbank handle
 Returns : a new Bio::DB::Genbank object
 Args    : -delay   number of seconds to delay between fetches (3s)
</pre>
<p>NOTE: There are other options that are used internally. By NCBI policy, this module introduces a 3s delay between fetches. If you are fetching multiple genbank ids, it is a good idea to use get</p> <h3>get_params</h3>
<pre> Title   : get_params
 Usage   : my %params = $self-&gt;get_params($mode)
 Function: Returns key,value pairs to be passed to NCBI database
           for either 'batch' or 'single' sequence retrieval method
 Returns : a key,value pair hash
 Args    : 'single' or 'batch' mode for retrieval
</pre> <h2>Routines Bio::DB::WebDBSeqI from Bio::DB::RandomAccessI</h2> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN')
 Function: Gets a Bio::Seq object by its name
 Returns : a Bio::Seq object
 Args    : the id (as a string) of a sequence
 Throws  : &quot;id does not exist&quot; exception
</pre> <h3>get_Seq_by_acc</h3>
<pre>  Title   : get_Seq_by_acc
  Usage   : $seq = $db-&gt;get_Seq_by_acc($acc);
  Function: Gets a Seq object by accession numbers
  Returns : a Bio::Seq object
  Args    : the accession number as a string
  Note    : For GenBank, this just calls the same code for get_Seq_by_id().
            Caveat: this normally works, but in rare cases simply passing the
            accession can lead to odd results, possibly due to unsynchronized
            NCBI ID servers. Using get_Seq_by_version() is slightly better, but
            using the unique identifier (GI) and get_Seq_by_id is the most
            consistent
  Throws  : &quot;id does not exist&quot; exception
</pre> <h3>get_Seq_by_gi</h3>
<pre> Title   : get_Seq_by_gi
 Usage   : $seq = $db-&gt;get_Seq_by_gi('405830');
 Function: Gets a Bio::Seq object by gi number
 Returns : A Bio::Seq object
 Args    : gi number (as a string)
 Throws  : &quot;gi does not exist&quot; exception
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by sequence version
 Returns : A Bio::Seq object
 Args    : accession.version (as a string)
 Note    : Caveat: this normally works, but using the unique identifier (GI) and
           get_Seq_by_id is the most consistent
 Throws  : &quot;acc.version does not exist&quot; exception
</pre> <h2>Routines implemented by Bio::DB::NCBIHelper</h2> <h3>get_Stream_by_query</h3>
<pre>  Title   : get_Stream_by_query
  Usage   : $seq = $db-&gt;get_Stream_by_query($query);
  Function: Retrieves Seq objects from Entrez 'en masse', rather than one
            at a time.  For large numbers of sequences, this is far superior
            than get_Stream_by_[id/acc]().
  Example :
  Returns : a Bio::SeqIO stream object
  Args    : $query :   An Entrez query string or a
            Bio::DB::Query::GenBank object.  It is suggested that you
            create a Bio::DB::Query::GenBank object and get the entry
            count before you fetch a potentially large stream.
</pre> <h3>get_Stream_by_id</h3>
<pre>  Title   : get_Stream_by_id
  Usage   : $stream = $db-&gt;get_Stream_by_id( [$uid1, $uid2] );
  Function: Gets a series of Seq objects by unique identifiers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of unique identifiers for
                   the desired sequence entries
</pre> <h3>get_Stream_by_acc</h3>
<pre>  Title   : get_Stream_by_acc
  Usage   : $seq = $db-&gt;get_Stream_by_acc([$acc1, $acc2]);
  Function: Gets a series of Seq objects by accession numbers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of accession numbers for
                   the desired sequence entries
  Note    : For GenBank, this just calls the same code for get_Stream_by_id()
</pre> <h3>get_Stream_by_gi</h3>
<pre>  Title   : get_Stream_by_gi
  Usage   : $seq = $db-&gt;get_Seq_by_gi([$gi1, $gi2]);
  Function: Gets a series of Seq objects by gi numbers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of gi numbers for
                   the desired sequence entries
  Note    : For GenBank, this just calls the same code for get_Stream_by_id()
</pre> <h3>get_Stream_by_batch</h3>
<pre>  Title   : get_Stream_by_batch
  Usage   : $seq = $db-&gt;get_Stream_by_batch($ref);
  Function: Retrieves Seq objects from Entrez 'en masse', rather than one
            at a time.
  Example :
  Returns : a Bio::SeqIO stream object
  Args    : $ref : either an array reference, a filename, or a filehandle
            from which to get the list of unique ids/accession numbers.
</pre>
<p>NOTE: This method is redundant and deprecated. Use <b>get_Stream_by_id()</b> instead.</p> <h3>get_request</h3>
<pre> Title   : get_request
 Usage   : my $url = $self-&gt;get_request
 Function: HTTP::Request
 Returns :
 Args    : %qualifiers = a hash of qualifiers (ids, format, etc)
</pre> <h3>default_format</h3>
<pre> Title   : default_format
 Usage   : my $format = $self-&gt;default_format
 Function: Returns default sequence format for this module
 Returns : string
 Args    : none
</pre>
