---
title: "Bio::AlignIO(3)"
name: "bio-alignio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio/"
description: "Bio::AlignIO – Handler for AlignIO Formats"
---

<p>Bio::AlignIO – Handler for AlignIO Formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::AlignIO;
    $inputfilename = "testaln.fasta";
    $in  = Bio::AlignIO-&gt;new(-file   =&gt; $inputfilename ,
                             -format =&gt; 'fasta');
    $out = Bio::AlignIO-&gt;new(-file   =&gt; "&gt;out.aln.pfam" ,
                             -format =&gt; 'pfam');
    while ( my $aln = $in-&gt;next_aln() ) {
        $out-&gt;write_aln($aln);
    }
    # OR
    use Bio::AlignIO;
    open MYIN, '&lt;', 'testaln.fasta' or die "Could not read file 'testaln.fasta': $!\n";
    $in  = Bio::AlignIO-&gt;newFh(-fh     =&gt; \*MYIN,
                               -format =&gt; 'fasta');
    open my $MYOUT, '&gt;', 'testaln.pfam' or die "Could not write file 'testaln.pfam': $!\n";
    $out = Bio::AlignIO-&gt;newFh(-fh     =&gt;  $MYOUT,
                               -format =&gt; 'pfam');
    # World's smallest Fasta&lt;-&gt;pfam format converter:
    print $out $_ while &lt;$in&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::AlignIO is a handler module for the formats in the AlignIO set, for example, Bio::AlignIO::fasta. It is the officially sanctioned way of getting at the alignment objects. The resulting alignment is a Bio::Align::AlignI-compliant object.</p>
<p>The idea is that you request an object for a particular format. All the objects have a notion of an internal file that is read from or written to. A particular AlignIO object instance is configured for either input or output, you can think of it as a stream object.</p>
<p>Each object has functions:</p>

<pre>   $stream-&gt;next_aln();
</pre>
<p>And:</p>

<pre>   $stream-&gt;write_aln($aln);
</pre>
<p>Also:</p>

<pre>   $stream-&gt;type() # returns 'INPUT' or 'OUTPUT'
</pre>
<p>As an added bonus, you can recover a filehandle that is tied to the AlignIO object, allowing you to use the standard &lt;&gt; and print operations to read and write alignment objects:</p>

<pre>    use Bio::AlignIO;
    # read from standard input
    $stream = Bio::AlignIO-&gt;newFh(-format =&gt; 'Fasta');
    while ( $aln = &lt;$stream&gt; ) {
             # do something with $aln
    }
</pre>
<p>And:</p>

<pre>    print $stream $aln; # when stream is in output mode
</pre>
<p>Bio::AlignIO is patterned on the Bio::SeqIO module and shares most of its features. One significant difference is that Bio::AlignIO usually handles IO for only a single alignment at a time, whereas Bio::SeqIO handles IO for multiple sequences in a single stream. The principal reason for this is that whereas simultaneously handling multiple sequences is a common requirement, simultaneous handling of multiple alignments is not. The only current exception is format &quot;bl2seq&quot; which parses results of the BLAST &quot;bl2seq&quot; program and which may produce several alignment pairs. This set of alignment pairs can be read using multiple calls to next_aln.</p> <h2>CONSTRUCTORS</h2> <h3>Bio::AlignIO-&gt;<b>new()</b></h3>
<pre>   $seqIO = Bio::AlignIO-&gt;new(-file =&gt; 'filename',   -format=&gt;$format);
   $seqIO = Bio::AlignIO-&gt;new(-fh   =&gt; \*FILEHANDLE, -format=&gt;$format);
   $seqIO = Bio::AlignIO-&gt;new(-format =&gt; $format);
   $seqIO = Bio::AlignIO-&gt;new(-fh =&gt; \*STDOUT, -format =&gt; $format);
</pre>
<p>The new class method constructs a new Bio::AlignIO object. The returned object can be used to retrieve or print alignment objects. new accepts the following parameters:</p>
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
<dd>You may provide <b>new()</b> with a previously-opened filehandle. For example, to read from STDIN:  <pre>   $seqIO = Bio::AlignIO-&gt;new(-fh =&gt; \*STDIN);
    </pre> <p>Note that you must pass filehandles as references to globs.</p> <p>If neither a filehandle nor a filename is specified, then the module will read from the @ARGV array or STDIN, using the familiar &lt;&gt; semantics.</p> </dd> 
<dt>-format</dt> 
<dd>Specify the format of the file. Supported formats include:  <pre>   bl2seq      Bl2seq Blast output
   clustalw    clustalw (.aln) format
   emboss      EMBOSS water and needle format
   fasta       FASTA format
   maf         Multiple Alignment Format
   mase        mase (seaview) format
   mega        MEGA format
   meme        MEME format
   msf         msf (GCG) format
   nexus       Swofford et al NEXUS format
   pfam        Pfam sequence alignment format
   phylip      Felsenstein PHYLIP format
   prodom      prodom (protein domain) format
   psi         PSI-BLAST format
   selex       selex (hmmer) format
   stockholm   stockholm format
    </pre> <p>Currently only those formats which were implemented in Bio::SimpleAlign have been incorporated into Bio::AlignIO. Specifically, &quot;mase&quot;, &quot;stockholm&quot; and &quot;prodom&quot; have only been implemented for input. See the specific module (e.g. Bio::AlignIO::prodom) for notes on supported versions.</p> <p>If no format is specified and a filename is given, then the module will attempt to deduce it from the filename suffix. If this is unsuccessful, &quot;fasta&quot; format is assumed.</p> <p>The format name is case insensitive; &quot;FASTA&quot;, &quot;Fasta&quot; and &quot;fasta&quot; are all treated equivalently.</p> </dd>
</dl> <h3>Bio::AlignIO-&gt;<b>newFh()</b></h3>
<pre>   $fh = Bio::AlignIO-&gt;newFh(-fh   =&gt; \*FILEHANDLE, -format=&gt;$format);
   # read from STDIN or use @ARGV:
   $fh = Bio::AlignIO-&gt;newFh(-format =&gt; $format);
</pre>
<p>This constructor behaves like new, but returns a tied filehandle rather than a Bio::AlignIO object. You can read sequences from this object using the familiar &lt;&gt; operator, and write to it using print. The usual array and $_ semantics work. For example, you can read all sequence objects into an array like this:</p>

<pre>  @sequences = &lt;$fh&gt;;
</pre>
<p>Other operations, such as <b>read()</b>, <b>sysread()</b>, <b>write()</b>, <b>close()</b>, and <b>printf()</b> are not supported.</p>
<dl> 
<dt>-flush</dt> 
<dd>By default, all files (or filehandles) opened for writing alignments will be flushed after each <b>write_aln()</b> making the file immediately usable. If you do not need this facility and would like to marginally improve the efficiency of writing multiple sequences to the same file (or filehandle), pass the -flush option '0' or any other value that evaluates as defined but false:  <pre>  my $clustal = Bio::AlignIO-&gt;new( -file   =&gt; &quot;&lt;prot.aln&quot;,
                                   -format =&gt; &quot;clustalw&quot; );
  my $msf = Bio::AlignIO-&gt;new(-file   =&gt; &quot;&gt;prot.msf&quot;,
                              -format =&gt; &quot;msf&quot;,
                              -flush  =&gt; 0 ); # go as fast as we can!
  while($seq = $clustal-&gt;next_aln) { $msf-&gt;write_aln($seq) }
    </pre> </dd>
</dl> <h2>OBJECT METHODS</h2>
<p>See below for more detailed summaries. The main methods are:</p> <h3>$alignment = $AlignIO-&gt;<b>next_aln()</b></h3>
<p>Fetch an alignment from a formatted file.</p> <h3>$AlignIO-&gt;write_aln($aln)</h3>
<p>Write the specified alignment to a file..</p> <h3><b>TIEHANDLE()</b>, <b>READLINE()</b>, <b>PRINT()</b></h3>
<p>These provide the tie interface. See perltie for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Peter Schattner</h2>
<p>Email: schattner@alum.mit.edu</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $stream = Bio::AlignIO-&gt;new(-file =&gt; $filename,
                                       -format =&gt; 'Format')
 Function: Returns a new seqstream
 Returns : A Bio::AlignIO::Handler initialised with
           the appropriate format
 Args    : -file =&gt; $filename
           -format =&gt; format
           -fh =&gt; filehandle to attach to
           -displayname_flat =&gt; 1 [optional]
                                to force the displayname to not show start/end
                                information
</pre> <h3>newFh</h3>
<pre> Title   : newFh
 Usage   : $fh = Bio::AlignIO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
 Function: does a new() followed by an fh()
 Example : $fh = Bio::AlignIO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
           $sequence = &lt;$fh&gt;;   # read a sequence object
           print $fh $sequence; # write a sequence object
 Returns : filehandle tied to the Bio::AlignIO::Fh class
 Args    :
</pre> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function:
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $sequence = &lt;$fh&gt;;   # read a sequence object
           print $fh $sequence; # write a sequence object
 Returns : filehandle tied to the Bio::AlignIO::Fh class
 Args    :
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $stream-&gt;format()
 Function: Get the alignment format
 Returns : alignment format
 Args    : none
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL AlignIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre> <h3>next_aln</h3>
<pre> Title   : next_aln
 Usage   : $aln = stream-&gt;next_aln
 Function: reads the next $aln object from the stream
 Returns : a Bio::Align::AlignI compliant object
 Args    :
</pre> <h3>write_aln</h3>
<pre> Title   : write_aln
 Usage   : $stream-&gt;write_aln($aln)
 Function: writes the $aln object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::Seq object
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Function:
 Example :
 Returns : guessed format of filename (lower case)
 Args    :
</pre> <h3>force_displayname_flat</h3>
<pre> Title   : force_displayname_flat
 Usage   : $obj-&gt;force_displayname_flat($newval)
 Function:
 Example :
 Returns : value of force_displayname_flat (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>alphabet</h3>
<pre> Title   : alphabet
 Usage   : $obj-&gt;alphabet($newval)
 Function: Get/Set alphabet for purpose of passing to Bio::LocatableSeq creation
 Example : $obj-&gt;alphabet('dna');
 Returns : value of alphabet (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
