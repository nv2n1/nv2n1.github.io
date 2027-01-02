---
title: "Bio::ASN1::Sequence::Indexer(3)"
name: "bio-asn1-sequence-indexer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-asn1-sequence-indexer/"
description: "Bio::ASN1::Sequence::Indexer – Indexes NCBI Sequence files."
---

<p>Bio::ASN1::Sequence::Indexer – Indexes NCBI Sequence files.</p> <h2>VERSION</h2>
<p>version 1.73</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::ASN1::Sequence::Indexer;
  # creating &amp; using the index is just a few lines
  my $inx = Bio::ASN1::Sequence::Indexer-&gt;new(
    -filename =&gt; 'seq.idx',
    -write_flag =&gt; 'WRITE'); # needed for make_index call, but if opening
                             # existing index file, don't set write flag!
  $inx-&gt;make_index('seq1.asn', 'seq2.asn');
  my $seq = $inx-&gt;fetch('AF093062'); # Bio::Seq obj for Sequence (doesn't work yet)
  # alternatively, if one prefers just a data structure instead of objects
  $seq = $inx-&gt;fetch_hash('AF093062'); # a hash produced by Bio::ASN1::Sequence
                            # that contains all data in the Sequence record</code></pre><h2>DESCRIPTION</h2>
<p>Bio::ASN1::Sequence::Indexer is a Perl Indexer for NCBI Sequence genome databases. It processes an ASN.1-formatted Sequence record and stores the file position for each record in a way compliant with Bioperl standard (in fact its a subclass of Bioperl's index objects).</p>
<p>Note that this module does not parse record, because it needs to run fast and grab only the gene ids. For parsing record, use Bio::ASN1::Sequence.</p>
<p>As with Bio::ASN1::Sequence, this module is best thought of as beta version - it works, but is not fully tested.</p> <h2>METHODS</h2> <h3>fetch</h3>
<pre>  Parameters: $geneid - id for the Sequence record to be retrieved
  Example:    my $hash = $indexer-&gt;fetch(10); # get Sequence #10
  Function:   fetch the data for the given Sequence id.
  Returns:    A Bio::Seq object produced by Bio::SeqIO::sequence
  Notes:      Bio::SeqIO::sequence does not exist and probably won't
                exist for a while!  So call fetch_hash instead
</pre> <h3>fetch_hash</h3>
<pre>  Parameters: $seqid - id for the Sequence record to be retrieved
  Example:    my $hash = $indexer-&gt;fetch_hash('AF093062');
  Function:   fetch a hash produced by Bio::ASN1::Sequence for given id
  Returns:    A data structure containing all data items from the Sequence
                record.
  Notes:      Alternative to fetch()
</pre> <h2>INTERNAL METHODS</h2> <h3>_version</h3> <h3>_type_stamp</h3> <h3>_index_file</h3> <h3>_file_format</h3> <h3>_file_handle</h3>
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
  Notes   : This function is copied from Bio::Index::Abstract. Once that module
              changes file handle code like I do below to fit perl 5.005_03, this
              sub would be removed from this module
</pre> <h2>PREREQUISITE</h2>
<p>Bio::ASN1::Sequence, Bioperl and all dependencies therein.</p> <h2>INSTALLATION</h2>
<p>Same as Bio::ASN1::EntrezGene</p> <h2>SEE ALSO</h2>
<p>Please check out perldoc for Bio::ASN1::EntrezGene for more info.</p> <h2>CITATION</h2>
<p>Liu, Mingyi, and Andrei Grigoriev. &quot;Fast parsers for Entrez Gene.&quot; Bioinformatics 21, no. 14 (2005): 3189-3190.</p> <h2>OPERATION SYSTEMS SUPPORTED</h2>
<p>Any OS that Perl &amp; Bioperl run on.</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org              - General discussion
  http://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-asn1-entrezgene/issues
</pre> <h2>AUTHOR</h2>
<p>Dr. Mingyi Liu &lt;mingyiliu@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2005 by Mingyi Liu, 2005 by GPC Biotech AG, and 2005 by Altana Research Institute.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
