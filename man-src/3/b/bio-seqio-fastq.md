---
title: "Bio::SeqIO::fastq(3)"
name: "bio-seqio-fastq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-fastq/"
description: "Bio::SeqIO::fastq – fastq sequence input/output stream"
---

<p>Bio::SeqIO::fastq – fastq sequence input/output stream</p> <h2>SYNOPSIS</h2>
<pre><code>  ################## pertains to FASTQ parsing only ##################
  # grabs the FASTQ parser, specifies the Illumina variant
  my $in = Bio::SeqIO-&gt;new(-format    =&gt; 'fastq-illumina',
                           -file      =&gt; 'mydata.fq');
  # simple 'fastq' format defaults to 'sanger' variant
  my $out = Bio::SeqIO-&gt;new(-format    =&gt; 'fastq',
                            -file      =&gt; '&gt;mydata.fq');
  # $seq is a Bio::Seq::Quality object
  while (my $seq = $in-&gt;next_seq) {
      $out-&gt;write_seq($seq);  # convert Illumina 1.3 to Sanger format
  }
  # for 4x faster parsing, one can do something like this for raw data
  use Bio::Seq::Quality;
  # $data is a hash reference containing all arguments to be passed to
  # the Bio::Seq::Quality constructor
  while (my $data = $in-&gt;next_dataset) {
      # process $data, such as trim, etc
      my $seq = Bio::Seq::Quality-&gt;new(%$data);
      # for now, write_seq only accepts Bio::Seq::Quality, but may be modified
      # to allow raw hash references for speed
      $out-&gt;write_seq($data);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object can transform Bio::Seq and Bio::Seq::Quality objects to and from FASTQ flat file databases.</p>
<p>FASTQ is a file format used frequently at the Sanger Centre and in next-gen sequencing to bundle a FASTA sequence and its quality data. A typical FASTQ entry takes the form:</p>

<pre>  @HCDPQ1D0501
  GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT.....
  +HCDPQ1D0501
  !''*((((***+))%%%++)(%%%%).1***-+*''))**55CCF&gt;&gt;&gt;&gt;&gt;&gt;CCCCCCC65.....
</pre>
<p>where:</p>

<pre>  @ = descriptor, followed by one or more sequence lines
  + = optional descriptor (if present, must match first one), followed by one or
      more qual lines
</pre>
<p>When writing FASTQ output the redundant descriptor following the '+' is by default left off to save disk space. If needed, one can set the <b>quality_header()</b> flag in order for this to be printed.</p> <h3>FASTQ and Bio::Seq::Quality mapping</h3>
<p>FASTQ files have sequence and quality data on single line or multiple lines, and the quality values are single-byte encoded. Data are mapped very simply to Bio::Seq::Quality instances:</p>

<pre>    Data                                        Bio::Seq::Quality method
    ------------------------------------------------------------------------
    first non-whitespace chars in descriptor    id^
    descriptor line                             desc^
    sequence lines                              seq
    quality                                     qual*
    FASTQ variant                               namespace
    ^ first nonwhitespace chars are id(), everything else after (to end of line)
      is in desc()
    * Converted to PHRED quality scores where applicable ('solexa')
</pre> <h3>FASTQ variants</h3>
<p>This parser supports all variants of FASTQ, including Illumina v 1.0 and 1.3:</p>

<pre>    variant                note
    -----------------------------------------------------------
    sanger                 original
    solexa                 Solexa, Inc. (2004), aka Illumina 1.0
    illumina               Illumina 1.3
</pre>
<p>The variant can be specified by passing by either passing the additional -variant parameter to the constructor:</p>

<pre>  my $in = Bio::SeqIO-&gt;new(-format    =&gt; 'fastq',
                           -variant   =&gt; 'solexa',
                           -file      =&gt; 'mysol.fq');
</pre>
<p>or by passing the format and variant together (Bio::SeqIO will now handle this and convert it accordingly to the proper argument):</p>

<pre>  my $in = Bio::SeqIO-&gt;new(-format    =&gt; 'fastq-solexa',
                           -file      =&gt; 'mysol.fq');
</pre>
<p>Variants can be converted back and forth from one another; however, due to the difference in scaling for solexa quality reads, converting from 'illumina' or 'sanger' FASTQ to solexa is not recommended.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHORS - Chris Fields (taken over from Tony Cox)</h2>
<p>Email: cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Bio::SeqIO interface methods</h2> <h3>next_seq</h3>
<pre> Title    : next_seq
 Usage    : $seq = $stream-&gt;next_seq()
 Function : returns the next sequence in the stream
 Returns  : Bio::Seq::Quality object
 Args     : NONE
 Status   : Stable
</pre> <h3>write_seq</h3>
<pre> Title    : write_seq
 Usage    : $stream-&gt;write_seq(@seq)
 Function : writes the $seq object into the stream
 Returns  : 1 for success and 0 for error
 Args     : Bio::Seq::Quality
 Note     : This now conforms to SeqIO spec (module output is same format as
            next_seq)
 Status   : Stable
</pre> <h3>variant</h3>
<pre> Title   : variant
 Usage   : $format  = $obj-&gt;variant();
 Function: Get and set method for the quality sequence variant.  This is
           important for indicating the encoding/decoding to be used for
           quality data.
           Current values accepted are:
            'sanger'   (original FASTQ)
                ASCII encoding from 33-126, PHRED quality score from 0 to 93
            'solexa'   (aka illumina1.0)
                ASCII encoding from 59-104, SOLEXA quality score from -5 to 40
            'illumina' (aka illumina1.3)
                ASCII encoding from 64-104, PHRED quality score from 0 to 40
            (Derived from the MAQ website):
            For 'solexa', scores are converted to PHRED qual scores using:
                $Q = 10 * log(1 + 10 ** (ord($sq) - 64) / 10.0)) / log(10)
 Returns : string
 Args    : new value, string
</pre> <h2>Plugin-specific methods</h2> <h3>next_dataset</h3>
<pre> Title    : next_dataset
 Usage    : $obj-&gt;next_dataset
 Function : returns a hash reference containing the parsed data
 Returns  : hash reference
 Args     : none
 Status   : Stable
</pre> <h3>write_fastq</h3>
<pre> Title   : write_fastq
 Usage   : $stream-&gt;write_fastq(@seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq::Quality object
 Status  : Deprecated (delegates to write_seq)
</pre> <h3>write_fasta</h3>
<pre> Title   : write_fasta
 Usage   : $stream-&gt;write_fasta(@seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq object
 Note    : This method does not currently delegate to Bio::SeqIO::fasta
           (maybe it should?).  Not sure whether we should keep this as a
           convenience method.
 Status  : Unstable
</pre> <h3>write_qual</h3>
<pre> Title   : write_qual
 Usage   : $stream-&gt;write_qual(@seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq::Quality object
 Note    : This method does not currently delegate to Bio::SeqIO::qual
           (maybe it should?).  Not sure whether we should keep this as a
           convenience method.
 Status  : Unstable
</pre> <h3>validate</h3>
<pre> Title    : validate
 Usage    : $obj-&gt;validate(0)
 Function : flag for format/qual range validation - default is 1, validate
 Returns  : Bool (0/1)
 Args     : Bool (0/1)
 Status   : Stable (may be moved to interface)
</pre> <h3>quality_header</h3>
<pre> Title    : quality_header
 Usage    : $obj-&gt;quality_header
 Function : flag for printing quality header - default is 0, no header
 Returns  : Bool (0/1)
 Args     : Bool (0/1)
 Status   : Unstable (name may change dep. on feedback)
</pre>
