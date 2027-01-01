---
title: "Bio::SeqIO::kegg(3)"
name: "bio-seqio-kegg"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-kegg/"
description: "Bio::SeqIO::kegg – KEGG sequence input/output stream"
---

<p>Bio::SeqIO::kegg – KEGG sequence input/output stream</p> <h2>SYNOPSIS</h2>
<pre><code>  # It is probably best not to use this object directly, but
  # rather go through the SeqIO handler system. Go:
  use Bio::SeqIO;
  $stream = Bio::SeqIO-&gt;new(-file =&gt; $filename, -format =&gt; 'KEGG');
  while ( my $seq = $stream-&gt;next_seq() ) {
        # do something with $seq
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class transforms KEGG gene records into Bio::Seq objects.</p> <h3>Mapping of record properties to object properties</h3>
<p>This section is supposed to document which sections and properties of a KEGG databank record end up where in the Bioperl object model. It is far from complete and presently focuses only on those mappings which may be non-obvious. $seq in the text refers to the Bio::Seq::RichSeqI implementing object returned by the parser for each record.</p>
<dl> 
<dt>'ENTRY'</dt> 
<dd> <pre> $seq-&gt;primary_id
    </pre> </dd> 
<dt>'NAME'</dt> 
<dd> <pre> $seq-&gt;display_id
    </pre> </dd> 
<dt>'DEFINITION'</dt> 
<dd> <pre> $seq-&gt;annotation-&gt;get_Annotations('description');
    </pre> </dd> 
<dt>'ORTHOLOG'</dt> 
<dd> <pre> grep {$_-&gt;database eq 'KO'} $seq-&gt;annotation-&gt;get_Annotations('dblink')
    </pre> </dd> 
<dt>'CLASS'</dt> 
<dd> <pre> grep {$_-&gt;database eq 'PATH'}
          $seq-&gt;annotation-&gt;get_Annotations('dblink')
    </pre> </dd> 
<dt>'POSITION'</dt> 
<dd>FIXME, NOT IMPLEMENTED</dd> 
<dt>'PATHWAY'</dt> 
<dd> <pre> for my $pathway ( $seq-&gt;annotation-&gt;get_Annotations('pathway') ) {
    #
 }
    </pre> </dd> 
<dt>'DBLINKS'</dt> 
<dd> <pre> $seq-&gt;annotation-&gt;get_Annotations('dblink')
    </pre> </dd> 
<dt>'CODON_USAGE'</dt> 
<dd>FIXME, NOT IMPLEMENTED</dd> 
<dt>'AASEQ'</dt> 
<dd> <pre> $seq-&gt;translate-&gt;seq
    </pre> </dd> 
<dt>'NTSEQ'</dt> 
<dd> <pre> $seq-E&lt;gt&gt;seq
    </pre> </dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Allen Day</h2>
<p>Email allenday@ucla.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = $stream-&gt;next_seq()
 Function: returns the next sequence in the stream
 Returns : Bio::Seq::RichSeq object
 Args    :
</pre> <h3>write_seq</h3>
<pre> Title   : write_seq
 Note    : write_seq() is not implemented for KEGG format output.
</pre>
