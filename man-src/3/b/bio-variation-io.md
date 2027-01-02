---
title: "Bio::Variation::IO(3)"
name: "bio-variation-io"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-io/"
description: "Bio::Variation::IO – Handler for sequence variation IO Formats"
---

<p>Bio::Variation::IO – Handler for sequence variation IO Formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Variation::IO;
    $in  = Bio::Variation::IO-&gt;new(-file =&gt; "inputfilename" , 
                                   -format =&gt; 'flat');
    $out = Bio::Variation::IO-&gt;new(-file =&gt; "&gt;outputfilename" ,
                                   -format =&gt; 'xml');
    while ( my $seq = $in-&gt;next() ) {
           $out-&gt;write($seq);
    }
  # or
    use Bio::Variation::IO;
    #input file format can be read from the file extension (dat|xml)
    $in  = Bio::Variation::IO-&gt;newFh(-file =&gt; "inputfilename");
    $out = Bio::Variation::IO-&gt;newFh(-format =&gt; 'xml');
    # World's shortest flat&lt;-&gt;xml format converter:
    print $out $_ while &lt;$in&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Variation::IO is a handler module for the formats in the Variation IO set (eg, Bio::Variation::IO::flat). It is the officially sanctioned way of getting at the format objects, which most people should use.</p>
<p>The structure, conventions and most of the code is inherited from Bio::SeqIO module. The main difference is that instead of using methods next_seq and write_seq, you drop '_seq' from the method names.</p>
<p>The idea is that you request a stream object for a particular format. All the stream objects have a notion of an internal file that is read from or written to. A particular SeqIO object instance is configured for either input or output. A specific example of a stream object is the Bio::Variation::IO::flat object.</p>
<p>Each stream object has functions</p>

<pre>   $stream-&gt;next();
</pre>
<p>and</p>

<pre>   $stream-&gt;write($seqDiff);
</pre>
<p>also</p>

<pre>   $stream-&gt;type() # returns 'INPUT' or 'OUTPUT'
</pre>
<p>As an added bonus, you can recover a filehandle that is tied to the SeqIO object, allowing you to use the standard &lt;&gt; and print operations to read and write sequence objects:</p>

<pre>    use Bio::Variation::IO;
    $stream = Bio::Variation::IO-&gt;newFh(-format =&gt; 'flat'); 
    # read from standard input
    while ( $seq = &lt;$stream&gt; ) {
           # do something with $seq
    }
</pre>
<p>and</p>

<pre>    print $stream $seq; # when stream is in output mode
</pre>
<p>This makes the simplest ever reformatter</p>

<pre>    #!/usr/local/bin/perl
    $format1 = shift;
    $format2 = shift;
    use Bio::Variation::IO;
    $in  = Bio::Variation::IO-&gt;newFh(-format =&gt; $format1 );
    $out = Bio::Variation::IO-&gt;newFh(-format =&gt; $format2 );
    print $out $_ while &lt;$in&gt;;
</pre> <h2>CONSTRUCTORS</h2> <h3>Bio::Variation::IO-&gt;<b>new()</b></h3>
<pre>   $seqIO = Bio::Variation::IO-&gt;new(-file =&gt; 'filename',   -format=&gt;$format);
   $seqIO = Bio::Variation::IO-&gt;new(-fh   =&gt; \*FILEHANDLE, -format=&gt;$format);
   $seqIO = Bio::Variation::IO-&gt;new(-format =&gt; $format);
</pre>
<p>The <b>new()</b> class method constructs a new Bio::Variation::IO object. The returned object can be used to retrieve or print BioSeq objects. <b>new()</b> accepts the following parameters:</p>
<dl> 
<dt>-file</dt> 
<dd>A file path to be opened for reading or writing. The usual Perl conventions apply:  <pre>   'file'       # open file for reading
   '&gt;file'      # open file for writing
   '&gt;&gt;file'     # open file for appending
   '+&lt;file'     # open file read/write
   'command |'  # open a pipe from the command
   '| command'  # open a pipe to the command
    </pre> </dd> 
<dt>-fh</dt> 
<dd>You may provide <b>new()</b> with a previously-opened filehandle. For example, to read from STDIN:  <pre>   $seqIO = Bio::Variation::IO-&gt;new(-fh =&gt; \*STDIN);
    </pre> <p>Note that you must pass filehandles as references to globs.</p> <p>If neither a filehandle nor a filename is specified, then the module will read from the @ARGV array or STDIN, using the familiar &lt;&gt; semantics.</p> </dd> 
<dt>-format</dt> 
<dd>Specify the format of the file. Supported formats include:  <pre>   flat        pseudo EMBL format
   xml         seqvar xml format
    </pre> <p>If no format is specified and a filename is given, then the module will attempt to deduce it from the filename. If this is unsuccessful, Fasta format is assumed.</p> <p>The format name is case insensitive. 'FLAT', 'Flat' and 'flat' are all supported.</p> </dd>
</dl> <h3>Bio::Variation::IO-&gt;<b>newFh()</b></h3>
<pre>   $fh = Bio::Variation::IO-&gt;newFh(-fh   =&gt; \*FILEHANDLE, -format=&gt;$format);
   $fh = Bio::Variation::IO-&gt;newFh(-format =&gt; $format);
   # etc.
   #e.g.
   $out = Bio::Variation::IO-&gt;newFh( '-FORMAT' =&gt; 'flat');
   print $out $seqDiff;
</pre>
<p>This constructor behaves like <b>new()</b>, but returns a tied filehandle rather than a Bio::Variation::IO object. You can read sequences from this object using the familiar &lt;&gt; operator, and write to it using <b>print()</b>. The usual array and $_ semantics work. For example, you can read all sequence objects into an array like this:</p>

<pre>  @mutations = &lt;$fh&gt;;
</pre>
<p>Other operations, such as <b>read()</b>, <b>sysread()</b>, <b>write()</b>, <b>close()</b>, and <b>printf()</b> are not supported.</p> <h2>OBJECT METHODS</h2>
<p>See below for more detailed summaries. The main methods are:</p> <h3>$sequence = $seqIO-&gt;<b>next()</b></h3>
<p>Fetch the next sequence from the stream.</p> <h3>$seqIO-&gt;write($sequence [,$another_sequence,...])</h3>
<p>Write the specified sequence(s) to the stream.</p> <h3><b>TIEHANDLE()</b>, <b>READLINE()</b>, <b>PRINT()</b></h3>
<p>These provide the tie interface. See perltie for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $stream = Bio::Variation::IO-&gt;new(-file =&gt; $filename, -format =&gt; 'Format')
 Function: Returns a new seqstream
 Returns : A Bio::Variation::IO::Handler initialised with the appropriate format
 Args    : -file =&gt; $filename
           -format =&gt; format
           -fh =&gt; filehandle to attach to
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $stream-&gt;format()
 Function: Get the variation format
 Returns : variation format
 Args    : none
</pre> <h3>next</h3>
<pre> Title   : next
 Usage   : $seqDiff = $stream-&gt;next
 Function: reads the next $seqDiff object from the stream
 Returns : a Bio::Variation::SeqDiff object
 Args    :
</pre> <h3>write</h3>
<pre> Title   : write
 Usage   : $stream-&gt;write($seq)
 Function: writes the $seq object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Variation::SeqDiff object
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Function:
 Example :
 Returns : guessed format of filename (lower case)
 Args    :
</pre>
