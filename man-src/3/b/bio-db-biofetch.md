---
title: "Bio::DB::BioFetch(3)"
name: "bio-db-biofetch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-biofetch/"
description: "Bio::DB::BioFetch – Database object interface to BioFetch retrieval"
---

<p>Bio::DB::BioFetch – Database object interface to BioFetch retrieval</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::BioFetch;
 $bf = Bio::DB::BioFetch-&gt;new();
 $seq = $bf-&gt;get_Seq_by_id('HSFOS');  # EMBL or SWALL ID
 # change formats, storage procedures
 $bf = Bio::DB::BioFetch-&gt;new(-format        =&gt; 'fasta',
                             -retrievaltype =&gt; 'tempfile',
                             -db            =&gt; 'EMBL');
 $stream = $bf-&gt;get_Stream_by_id(['HSFOS','J00231']);
 while (my $s = $stream-&gt;next_seq) {
    print $s-&gt;seq,"\n";
 }
 # get a RefSeq entry
 $bf-&gt;db('refseq');
 eval {
     $seq = $bf-&gt;get_Seq_by_version('NM_006732.1'); # RefSeq VERSION
 };
 print "accession is ", $seq-&gt;accession_number, "\n" unless $@;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::BioFetch is a guaranteed best effort sequence entry fetching method. It goes to the Web-based dbfetch server located at the EBI (http://www.ebi.ac.uk/Tools/dbfetch/dbfetch) to retrieve sequences in the EMBL or GenBank sequence repositories.</p>
<p>This module implements all the Bio::DB::RandomAccessI interface, plus the <b>get_Stream_by_id()</b> and <b>get_Stream_by_acc()</b> methods that are found in the Bio::DB::SwissProt interface.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email Lincoln Stein &lt;lstein@cshl.org&lt;</p>
<p>Also thanks to Heikki Lehvaslaiho &lt;heikki-at-bioperl-dot-org&gt; for the BioFetch server and interface specification.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $bf = Bio::DB::BioFetch-&gt;new(@args)
 Function: Construct a new Bio::DB::BioFetch object
 Returns : a Bio::DB::BioFetch object
 Args    : see below
 Throws  :
</pre>
<p>@args are standard -name=&gt;value options as listed in the following table. If you do not provide any options, the module assumes reasonable defaults.</p>

<pre>  Option         Value                            Default
  ------         -----                            -------
  -baseaddress   location of dbfetch server       http://www.ebi.ac.uk/Tools/dbfetch/dbfetch
  -retrievaltype &quot;tempfile&quot; or &quot;io_string&quot;        io_string
  -format        &quot;embl&quot;, &quot;fasta&quot;, &quot;swissprot&quot;,    embl
                  or &quot;genbank&quot;
  -db            &quot;embl&quot;, &quot;genbank&quot; or &quot;swissprot&quot; embl
</pre> <h3>new_from_registry</h3>
<pre> Title   : new_from_registry
 Usage   : $biofetch = $db-&gt;new_from_registry(%config)
 Function: Creates a BioFetch object from the registry config hash
 Returns : itself
 Args    : A configuration hash (see Registry.pm)
 Throws  :
</pre> <h3>get_Seq_by_id</h3>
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
 Throws  : &quot;acc.version does not exist&quot; exception
</pre> <h3>get_Stream_by_id</h3>
<pre>  Title   : get_Stream_by_id
  Usage   : $stream = $db-&gt;get_Stream_by_id( [$uid1, $uid2] );
  Function: Gets a series of Seq objects by unique identifiers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of unique identifiers for
                   the desired sequence entries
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
  Function: Get a series of Seq objects by their IDs
  Example :
  Returns : a Bio::SeqIO stream object
  Args    : $ref : an array reference containing a list of unique
            ids/accession numbers.
</pre>
<p>In some of the Bio::DB::* moduels, <b>get_Stream_by_id()</b> is called <b>get_Stream_by_batch()</b>. Since there seems to be no consensus, this is provided as an alias.</p> <h2>The remainder of these methods are for internal use</h2> <h3>get_request</h3>
<pre> Title   : get_request
 Usage   : my $url = $self-&gt;get_request
 Function: returns a HTTP::Request object
 Returns :
 Args    : %qualifiers = a hash of qualifiers (ids, format, etc)
</pre> <h3>default_format</h3>
<pre> Title   : default_format
 Usage   : $format = $self-&gt;default_format
 Function: return the default format
 Returns : a string
 Args    :
</pre> <h3>default_db</h3>
<pre> Title   : default_db
 Usage   : $db = $self-&gt;default_db
 Function: return the default database
 Returns : a string
 Args    :
</pre> <h3>db</h3>
<pre> Title   : db
 Usage   : $db = $self-&gt;db([$db])
 Function: get/set the database
 Returns : a string
 Args    : new database
</pre> <h3>postprocess_data</h3>
<pre> Title   : postprocess_data
 Usage   : $self-&gt;postprocess_data ( 'type' =&gt; 'string',
                                     'location' =&gt; \$datastr);
 Function: process downloaded data before loading into a Bio::SeqIO
 Returns : void
 Args    : hash with two keys - 'type' can be 'string' or 'file'
                              - 'location' either file location or string
                                 reference containing data
</pre> <h3>request_format</h3>
<pre> Title   : request_format
 Usage   : my ($req_format, $ioformat) = $self-&gt;request_format;
           $self-&gt;request_format(&quot;genbank&quot;);
           $self-&gt;request_format(&quot;fasta&quot;);
 Function: Get/Set sequence format retrieval. The get-form will normally not
           be used outside of this and derived modules.
 Returns : Array of two strings, the first representing the format for
           retrieval, and the second specifying the corresponding SeqIO format.
 Args    : $format = sequence format
</pre> <h3>Bio::DB::WebDBSeqI methods</h3>
<p>Overriding WebDBSeqI method to help newbies to retrieve sequences. EMBL database is all too often passed RefSeq accessions. This redirects those calls. See Bio::DB::RefSeq.</p> <h3>get_Stream_by_acc</h3>
<pre>  Title   : get_Stream_by_acc
  Usage   : $seq = $db-&gt;get_Seq_by_acc([$acc1, $acc2]);
  Function: Gets a series of Seq objects by accession numbers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of accession numbers for
                   the desired sequence entries
</pre> <h3>_check_id</h3>
<pre>  Title   : _check_id
  Usage   :
  Function: Throw on whole chromosome NCBI sequences not in sequence databases
            and redirect RefSeq accession requests sent to EMBL.
  Returns :
  Args    : $id(s), $string
  Throws  : if accessionn number indicates whole chromosome NCBI sequence
</pre>
