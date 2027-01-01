---
title: "Bio::SeqIO(3)"
name: "bio-seqio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio/"
description: "Bio::SeqIO – Handler for SeqIO Formats"
---

<p>Bio::SeqIO – Handler for SeqIO Formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::SeqIO;
    $in  = Bio::SeqIO-&gt;new(-file =&gt; "inputfilename" ,
                           -format =&gt; 'Fasta');
    $out = Bio::SeqIO-&gt;new(-file =&gt; "&gt;outputfilename" ,
                           -format =&gt; 'EMBL');
    while ( my $seq = $in-&gt;next_seq() ) {
        $out-&gt;write_seq($seq);
    }
  # Now, to actually get at the sequence object, use the standard Bio::Seq
  # methods (look at Bio::Seq if you don't know what they are)
    use Bio::SeqIO;
    $in  = Bio::SeqIO-&gt;new(-file =&gt; "inputfilename" ,
                           -format =&gt; 'genbank');
    while ( my $seq = $in-&gt;next_seq() ) {
       print "Sequence ",$seq-&gt;id, " first 10 bases ",
             $seq-&gt;subseq(1,10), "\n";
    }
  # The SeqIO system does have a filehandle binding. Most people find this
  # a little confusing, but it does mean you can write the world's
  # smallest reformatter
    use Bio::SeqIO;
    $in  = Bio::SeqIO-&gt;newFh(-file =&gt; "inputfilename" ,
                             -format =&gt; 'Fasta');
    $out = Bio::SeqIO-&gt;newFh(-format =&gt; 'EMBL');
    # World's shortest Fasta&lt;-&gt;EMBL format converter:
    print $out $_ while &lt;$in&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqIO is a handler module for the formats in the SeqIO set (eg, Bio::SeqIO::fasta). It is the officially sanctioned way of getting at the format objects, which most people should use.</p>
<p>The Bio::SeqIO system can be thought of like biological file handles. They are attached to filehandles with smart formatting rules (eg, genbank format, or EMBL format, or binary trace file format) and can either read or write sequence objects (Bio::Seq objects, or more correctly, Bio::SeqI implementing objects, of which Bio::Seq is one such object). If you want to know what to do with a Bio::Seq object, read Bio::Seq.</p>
<p>The idea is that you request a stream object for a particular format. All the stream objects have a notion of an internal file that is read from or written to. A particular SeqIO object instance is configured for either input or output. A specific example of a stream object is the Bio::SeqIO::fasta object.</p>
<p>Each stream object has functions</p>

<pre>   $stream-&gt;next_seq();
</pre>
<p>and</p>

<pre>   $stream-&gt;write_seq($seq);
</pre>
<p>As an added bonus, you can recover a filehandle that is tied to the SeqIO object, allowing you to use the standard &lt;&gt; and print operations to read and write sequence objects:</p>

<pre>    use Bio::SeqIO;
    $stream = Bio::SeqIO-&gt;newFh(-format =&gt; 'Fasta',
                                -fh     =&gt; \*ARGV);
    # read from standard input or the input filenames
    while ( $seq = &lt;$stream&gt; ) {
        # do something with $seq
    }
</pre>
<p>and</p>

<pre>    print $stream $seq; # when stream is in output mode
</pre>
<p>This makes the simplest ever reformatter</p>

<pre>    #!/usr/bin/perl
    use strict;
    my $format1 = shift;
    my $format2 = shift || die
       &quot;Usage: reformat format1 format2 &lt; input &gt; output&quot;;
    use Bio::SeqIO;
    my $in  = Bio::SeqIO-&gt;newFh(-format =&gt; $format1, -fh =&gt; \*ARGV );
    my $out = Bio::SeqIO-&gt;newFh(-format =&gt; $format2 );
    # Note: you might want to quote -format to keep older
    # perl's from complaining.
    print $out $_ while &lt;$in&gt;;
</pre> <h2>CONSTRUCTORS</h2> <h3>Bio::SeqIO-&gt;<b>new()</b></h3>
<pre>   $seqIO = Bio::SeqIO-&gt;new(-file   =&gt; 'seqs.fasta', -format =&gt; $format);
   $seqIO = Bio::SeqIO-&gt;new(-fh     =&gt; \*FILEHANDLE, -format =&gt; $format);
   $seqIO = Bio::SeqIO-&gt;new(-string =&gt; $string     , -format =&gt; $format);
   $seqIO = Bio::SeqIO-&gt;new(-format =&gt; $format);
</pre>
<p>The <b>new()</b> class method constructs a new Bio::SeqIO object. The returned object can be used to retrieve or print Seq objects. <b>new()</b> accepts the following parameters:</p>
<dl> 
<dt>-file</dt> 
<dd>A file path to be opened for reading or writing. The usual Perl conventions apply:  <pre>   'file'       # open file for reading
   '&gt;file'      # open file for writing
   '&gt;&gt;file'     # open file for appending
   '+&lt;file'     # open file read/write
    </pre> <p>To read from or write to a piped command, open a filehandle and use the -fh option.</p> </dd> 
<dt>-fh</dt> 
<dd>You may use <b>new()</b> with a opened filehandle, provided as a glob reference. For example, to read from STDIN:  <pre>   my $seqIO = Bio::SeqIO-&gt;new(-fh =&gt; \*STDIN);
    </pre> <p>A string filehandle is handy if you want to modify the output in the memory, before printing it out. The following program reads in EMBL formatted entries from a file and prints them out in fasta format with some HTML tags:</p>  <pre>  use Bio::SeqIO;
  use IO::String;
  my $in = Bio::SeqIO-&gt;new(-file =&gt; &quot;emblfile&quot;,
                           -format =&gt; 'EMBL');
  while ( my $seq = $in-&gt;next_seq() ) {
      # the output handle is reset for every file
      my $stringio = IO::String-&gt;new($string);
      my $out = Bio::SeqIO-&gt;new(-fh =&gt; $stringio,
                                -format =&gt; 'fasta');
      # output goes into $string
      $out-&gt;write_seq($seq);
      # modify $string
      $string =~ s|(&gt;)(\w+)|$1&lt;font color=&quot;Red&quot;&gt;$2&lt;/font&gt;|g;
      # print into STDOUT
      print $string;
  }
    </pre> <p>Filehandles can also be used to read from or write to a piped command:</p>  <pre>  use Bio::SeqIO;
  #convert .fastq.gz to .fasta
  open my $zcat, 'zcat seq.fastq.gz |' or die $!;
  my $in=Bio::SeqIO-&gt;new(-fh=&gt;$zcat,
                         -format=&gt;'fastq');
  my $out=Bio::SeqIO-&gt;new(-file=&gt;'&gt;seq.fasta',
                          -format=&gt;'fasta');
  while (my $seq=$in-&gt;next_seq) {
      $out-&gt;write_seq($seq)
  }
    </pre> </dd> 
<dt>-string</dt> 
<dd>A string to read the sequences from. For example:  <pre>   my $string = &quot;&gt;seq1\nACGCTAGCTAGC\n&quot;;
   my $seqIO = Bio::SeqIO-&gt;new(-string =&gt; $string);
    </pre> </dd> 
<dt>-format</dt> 
<dd>Specify the format of the file. Supported formats include fasta, genbank, embl, swiss (SwissProt), Entrez Gene and tracefile formats such as abi (ABI) and scf. There are many more, for a complete listing see the SeqIO HOWTO (&lt;http://bioperl.org/howtos/SeqIO_HOWTO.html&gt;). <p>If no format is specified and a filename is given then the module will attempt to deduce the format from the filename suffix. If there is no suffix that Bioperl understands then it will attempt to guess the format based on file content. If this is unsuccessful then SeqIO will throw a fatal error.</p> <p>The format name is case-insensitive: 'FASTA', 'Fasta' and 'fasta' are all valid.</p> </dd> 
<dt>-alphabet</dt> 
<dd>Sets the alphabet ('dna', 'rna', or 'protein'). When the alphabet is set then Bioperl will not attempt to guess what the alphabet is. This may be important because Bioperl does not always guess correctly.</dd> 
<dt>-flush</dt> 
<dd>By default, all files (or filehandles) opened for writing sequences will be flushed after each <b>write_seq()</b> (making the file immediately usable). If you do not need this facility and would like to marginally improve the efficiency of writing multiple sequences to the same file (or filehandle), pass the -flush option '0' or any other value that evaluates as defined but false:  <pre>  my $gb = Bio::SeqIO-&gt;new(-file   =&gt; &quot;&lt;gball.gbk&quot;,
                           -format =&gt; &quot;gb&quot;);
  my $fa = Bio::SeqIO-&gt;new(-file   =&gt; &quot;&gt;gball.fa&quot;,
                           -format =&gt; &quot;fasta&quot;,
                           -flush  =&gt; 0); # go as fast as we can!
  while($seq = $gb-&gt;next_seq) { $fa-&gt;write_seq($seq) }
    </pre> </dd> 
<dt>-seqfactory</dt> 
<dd>Provide a Bio::Factory::SequenceFactoryI object. See the <b>sequence_factory()</b> method.</dd> 
<dt>-locfactory</dt> 
<dd>Provide a Bio::Factory::LocationFactoryI object. See the <b>location_factory()</b> method.</dd> 
<dt>-objbuilder</dt> 
<dd>Provide a Bio::Factory::ObjectBuilderI object. See the <b>object_builder()</b> method.</dd>
</dl> <h3>Bio::SeqIO-&gt;<b>newFh()</b></h3>
<pre>   $fh = Bio::SeqIO-&gt;newFh(-fh =&gt; \*FILEHANDLE, -format=&gt;$format);
   $fh = Bio::SeqIO-&gt;newFh(-format =&gt; $format);
   # etc.
</pre>
<p>This constructor behaves like <b>new()</b>, but returns a tied filehandle rather than a Bio::SeqIO object. You can read sequences from this object using the familiar &lt;&gt; operator, and write to it using <b>print()</b>. The usual array and $_ semantics work. For example, you can read all sequence objects into an array like this:</p>

<pre>  @sequences = &lt;$fh&gt;;
</pre>
<p>Other operations, such as <b>read()</b>, <b>sysread()</b>, <b>write()</b>, <b>close()</b>, and <b>printf()</b> are not supported.</p> <h2>OBJECT METHODS</h2>
<p>See below for more detailed summaries. The main methods are:</p> <h3>$sequence = $seqIO-&gt;<b>next_seq()</b></h3>
<p>Fetch the next sequence from the stream, or nothing if no more.</p> <h3>$seqIO-&gt;write_seq($sequence [,$another_sequence,...])</h3>
<p>Write the specified sequence(s) to the stream.</p> <h3><b>TIEHANDLE()</b>, <b>READLINE()</b>, <b>PRINT()</b></h3>
<p>These provide the tie interface. See perltie for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>

<pre> bioperl-l@bioperl.org
</pre>
<p>rather than to the module maintainer directly. Many experienced and responsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney, Lincoln Stein</h2>
<p>Email birney@ebi.ac.uk <br/> lstein@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $stream = Bio::SeqIO-&gt;new(-file =&gt; 'sequences.fasta',
                                     -format =&gt; 'fasta');
 Function: Returns a new sequence stream
 Returns : A Bio::SeqIO stream initialised with the appropriate format
 Args    : Named parameters indicating where to read the sequences from or to
           write them to:
             -file   =&gt; filename, OR
             -fh     =&gt; filehandle to attach to, OR
             -string =&gt; string
           Additional arguments, all with reasonable defaults:
             -format     =&gt; format of the sequences, usually auto-detected
             -alphabet   =&gt; 'dna', 'rna', or 'protein'
             -flush      =&gt; 0 or 1 (default: flush filehandles after each write)
             -seqfactory =&gt; sequence factory
             -locfactory =&gt; location factory
             -objbuilder =&gt; object builder
</pre>
<p>See Bio::SeqIO::Handler</p> <h3>newFh</h3>
<pre> Title   : newFh
 Usage   : $fh = Bio::SeqIO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
 Function: Does a new() followed by an fh()
 Example : $fh = Bio::SeqIO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
           $sequence = &lt;$fh&gt;;   # read a sequence object
           print $fh $sequence; # write a sequence object
 Returns : filehandle tied to the Bio::SeqIO::Fh class
 Args    :
</pre>
<p>See Bio::SeqIO::Fh</p> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function: Get or set the IO filehandle
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $sequence = &lt;$fh&gt;;   # read a sequence object
           print $fh $sequence; # write a sequence object
 Returns : filehandle tied to Bio::SeqIO class
 Args    : none
</pre> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : $seq = stream-&gt;next_seq
 Function: Reads the next sequence object from the stream and returns it.
           Certain driver modules may encounter entries in the stream
           that are either misformatted or that use syntax not yet
           understood by the driver. If such an incident is
           recoverable, e.g., by dismissing a feature of a feature
           table or some other non-mandatory part of an entry, the
           driver will issue a warning. In the case of a
           non-recoverable situation an exception will be thrown.  Do
           not assume that you can resume parsing the same stream
           after catching the exception. Note that you can always turn
           recoverable errors into exceptions by calling
           $stream-&gt;verbose(2).
 Returns : a Bio::Seq sequence object, or nothing if no more sequences
           are available
 Args    : none
</pre>
<p>See Bio::Root::RootI, Bio::Factory::SeqStreamI, Bio::Seq</p> <h3>write_seq</h3>
<pre> Title   : write_seq
 Usage   : $stream-&gt;write_seq($seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq object
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $stream-&gt;format()
 Function: Get the sequence format
 Returns : sequence format, e.g. fasta, fastq
 Args    : none
</pre> <h3>alphabet</h3>
<pre> Title   : alphabet
 Usage   : $self-&gt;alphabet($newval)
 Function: Set/get the molecule type for the Seq objects to be created.
 Example : $seqio-&gt;alphabet('protein')
 Returns : value of alphabet: 'dna', 'rna', or 'protein'
 Args    : newvalue (optional)
 Throws  : Exception if the argument is not one of 'dna', 'rna', or 'protein'
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL SeqIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre> <h3>_concatenate_lines</h3>
<pre> Title   : _concatenate_lines
 Usage   : $s = _concatenate_lines($line, $continuation_line)
 Function: Private. Concatenates two strings assuming that the second stems
           from a continuation line of the first. Adds a space between both
           unless the first ends with a dash.
           Takes care of either arg being empty.
 Example :
 Returns : A string.
 Args    :
</pre> <h3>_filehandle</h3>
<pre> Title   : _filehandle
 Usage   : $obj-&gt;_filehandle($newval)
 Function: This method is deprecated. Call _fh() instead.
 Example :
 Returns : value of _filehandle
 Args    : newvalue (optional)
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Function: guess format based on file suffix
 Example :
 Returns : guessed format of filename (lower case)
 Args    :
 Notes   : formats that _filehandle() will guess include fasta,
           genbank, scf, pir, embl, raw, gcg, ace, bsml, swissprot,
           fastq and phd/phred
</pre> <h3>sequence_factory</h3>
<pre> Title   : sequence_factory
 Usage   : $seqio-&gt;sequence_factory($seqfactory)
 Function: Get/Set the Bio::Factory::SequenceFactoryI
 Returns : Bio::Factory::SequenceFactoryI
 Args    : [optional] Bio::Factory::SequenceFactoryI
</pre> <h3>object_factory</h3>
<pre> Title   : object_factory
 Usage   : $obj-&gt;object_factory($newval)
 Function: This is an alias to sequence_factory with a more generic name.
 Example :
 Returns : value of object_factory (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>sequence_builder</h3>
<pre> Title   : sequence_builder
 Usage   : $seqio-&gt;sequence_builder($seqfactory)
 Function: Get/Set the Bio::Factory::ObjectBuilderI used to build sequence
           objects. This applies to rich sequence formats only, e.g. genbank
           but not fasta.
           If you do not set the sequence object builder yourself, it
           will in fact be an instance of L&lt;Bio::Seq::SeqBuilder&gt;, and
           you may use all methods documented there to configure it.
 Returns : a Bio::Factory::ObjectBuilderI compliant object
 Args    : [optional] a Bio::Factory::ObjectBuilderI compliant object
</pre> <h3>location_factory</h3>
<pre> Title   : location_factory
 Usage   : $seqio-&gt;location_factory($locfactory)
 Function: Get/Set the Bio::Factory::LocationFactoryI object to be used for
           location string parsing
 Returns : a Bio::Factory::LocationFactoryI implementing object
 Args    : [optional] on set, a Bio::Factory::LocationFactoryI implementing
           object.
</pre>
