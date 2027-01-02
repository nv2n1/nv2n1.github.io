---
title: "Bio::DB::GenPept(3)"
name: "bio-db-genpept"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-genpept/"
description: "Bio::DB::GenPept – Database object interface to GenPept"
---

<p>Bio::DB::GenPept – Database object interface to GenPept</p> <h2>SYNOPSIS</h2>
<pre><code>    $gb = Bio::DB::GenPept-&gt;new();
    $seq = $gb-&gt;get_Seq_by_id('195055'); # Unique ID
    # or ...
    $seq = $gb-&gt;get_Seq_by_acc('P09651.5'); # Accession Number
    my $seqio = $gb-&gt;get_Stream_by_id(['195055', 'P09651.5']);
    while( my $seq = $seqio-&gt;next_seq ) {
            print "seq is is ", $seq-&gt;display_id, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Allows the dynamic retrieval of Sequence objects (Bio::Seq) from the GenPept database at NCBI, via an Entrez query.</p>
<p>WARNING: Please do NOT spam the Entrez web server with multiple requests. NCBI offers Batch Entrez for this purpose. Batch Entrez support will likely be supported in a future version of DB::GenPept.</p>
<p>Currently the only return format supported by NCBI Entrez for GenPept database is GenPept format, so any format specification passed to GenPept will be ignored still be forced to GenPept format (which is just GenBank format).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_params</h3>
<pre> Title   : get_params
 Usage   : my %params = $self-&gt;get_params($mode)
 Function: Returns key,value pairs to be passed to NCBI database
           for either 'batch' or 'single' sequence retrieval method
 Returns : a key,value pair hash
 Args    : 'single' or 'batch' mode for retrieval
</pre> <h3>default_format</h3>
<pre> Title   : default_format
 Usage   : my $format = $self-&gt;default_format
 Function: Returns default sequence format for this module
 Returns : string
 Args    : none
</pre> <h2>Routines from Bio::DB::WebDBSeqI and Bio::DB::RandomAccessI</h2> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id('P09651.5')
 Function: Gets a Bio::Seq object by its name
 Returns : a Bio::Seq object
 Args    : the id (as a string) of a sequence
 Throws  : &quot;id does not exist&quot; exception
</pre> <h3>get_Seq_by_acc</h3>
<pre>  Title   : get_Seq_by_acc
  Usage   : $seq = $db-&gt;get_Seq_by_acc('AAC73346');
  Function: Gets a Seq objects by accession number
  Returns : Bio::Seq object
  Args    : accession number to retrieve by
</pre> <h2>Routines implemented by Bio::DB::NCBIHelper</h2> <h3>get_request</h3>
<pre> Title   : get_request
 Usage   : my $url = $self-&gt;get_request
 Function: HTTP::Request
 Returns :
 Args    : %qualifiers = a hash of qualifiers (ids, format, etc)
</pre> <h3>get_Stream_by_id</h3>
<pre>  Title   : get_Stream_by_id
  Usage   : $stream = $db-&gt;get_Stream_by_id( [$uid1, $uid2] );
  Function: Gets a series of Seq objects by unique identifiers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of unique identifiers for
                   the desired sequence entries
</pre> <h3>get_Stream_by_acc (2)</h3>
<pre>  Title   : get_Stream_by_acc
  Usage   : $seq = $db-&gt;get_Stream_by_acc($acc);
  Function: Gets a series of Seq objects by accession numbers
  Returns : a Bio::SeqIO stream object
  Args    : $ref : a reference to an array of accession numbers for
                   the desired sequence entries
  Note    : For GenBank, this just calls the same code for get_Stream_by_id()
</pre> <h3>get_Stream_by_query</h3>
<pre>  Title   : get_Stream_by_query
  Usage   : $seq = $db-&gt;get_Stream_by_query('ROA1_HUMAN');
  Function: Gets a series of Seq objects by unique display_id
  Returns : a Bio::SeqIO stream object
  Args    : $ref : display_id to query by
</pre> <h3>request_format</h3>
<pre> Title   : request_format
 Usage   : my $format = $self-&gt;request_format;
           $self-&gt;request_format($format);
 Function: Get/Set sequence format retrieval
 Returns : string representing format
 Args    : $format = sequence format
</pre>
