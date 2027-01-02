---
title: "Bio::DB::EntrezGene(3)"
name: "bio-db-entrezgene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-entrezgene/"
description: "Bio::DB::EntrezGene – Database object interface to Entrez Gene"
---

<p>Bio::DB::EntrezGene – Database object interface to Entrez Gene</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::DB::EntrezGene;
    my $db = Bio::DB::EntrezGene-&gt;new;
    my $seq = $db-&gt;get_Seq_by_id(2); # Gene id
    # or ...
    my $seqio = $db-&gt;get_Stream_by_id([2, 4693, 3064]); # Gene ids
    while ( my $seq = $seqio-&gt;next_seq ) {
            print "id is ", $seq-&gt;display_id, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Allows the dynamic retrieval of Sequence objects from the Entrez Gene database at NCBI, via an Entrez query using Gene ids.</p>
<p>This module requires the CPAN Bio::ASN1 module.</p>
<p>WARNING: Please do NOT spam the Entrez web server with multiple requests. NCBI offers Batch Entrez for this purpose.</p> <h2>NOTES</h2>
<p>The Entrez eutils API does not allow Entrez Gene queries by name as of this writing, therefore there are only get_Seq_by_id and get_Stream_by_id methods in this module, and these expect Gene ids. There are no get_Seq_by_acc or get_Stream_by_acc methods.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Brian Osborne</h2>
<p>Email bosborne at alum.mit.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_params</h3>
<pre> Title   : get_params
 Usage   : my %params = $self-&gt;get_params($mode)
 Function: Returns key,value pairs to be passed to NCBI database
           for either 'batch' or 'single' sequence retrieval method
 Returns : A key,value pair hash
 Args    : 'single' or 'batch' mode for retrieval
</pre> <h3>default_format</h3>
<pre> Title   : default_format
 Usage   : my $format = $self-&gt;default_format
 Function: Returns default sequence format for this module
 Returns : string
 Args    : none
</pre> <h2>Routines from Bio::DB::WebDBSeqI and Bio::DB::RandomAccessI</h2> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id(2)
 Function: Gets a Bio::Seq object by its name
 Returns : A Bio::Seq object
 Args    : Gene id
 Throws  : &quot;id does not exist&quot; exception
</pre> <h2>Routines implemented by Bio::DB::NCBIHelper</h2> <h3>get_request</h3>
<pre> Title   : get_request
 Usage   : my $url = $self-&gt;get_request
 Function: HTTP::Request
 Returns : 
 Args    : %qualifiers = a hash of qualifiers (ids, format, etc)
</pre> <h3>get_Stream_by_id</h3>
<pre>  Title   : get_Stream_by_id
  Usage   : $stream = $db-&gt;get_Stream_by_id( [$gid1, $gid2] );
  Function: Gets a series of Seq objects using Gene ids
  Returns : A Bio::SeqIO stream object
  Args    : A reference to an array of Gene ids
</pre> <h3>request_format</h3>
<pre> Title   : request_format
 Usage   : my $format = $self-&gt;request_format;
           $self-&gt;request_format($format);
 Function: Get or set sequence format retrieval
 Returns : String representing format
 Args    : $format = sequence format
</pre>
