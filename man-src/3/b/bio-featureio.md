---
title: "Bio::FeatureIO(3)"
name: "bio-featureio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureio/"
description: "Bio::FeatureIO – Handler for FeatureIO"
---

<p>Bio::FeatureIO – Handler for FeatureIO</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::FeatureIO;
  #read from a file
  $in  = Bio::FeatureIO-&gt;new(-file =&gt; "my.gff" , -format =&gt; 'GFF');
  #read from a filehandle
  $in  = Bio::FeatureIO-&gt;new(-fh =&gt; \*GFF , -format =&gt; 'GFF');
  #read features already attached to a sequence
  my $feat = Bio::FeatureIO-&gt;new(-seq =&gt; $seq , -format =&gt; 'features');
  #read new features for existing sequence
  my $seq = Bio::FeatureIO-&gt;new(-seq =&gt; $seq , -format =&gt; 'Das');
  #write out features
  $out = Bio::FeatureIO-&gt;new(-file    =&gt; "&gt;outputfilename" ,
                             -format  =&gt; 'GFF' ,
                             -version =&gt; 3);
  while ( my $feature = $in-&gt;next_feature() ) {
    $out-&gt;write_feature($feature);
  }</code></pre><h2>DESCRIPTION</h2>
<p>An I/O iterator subsystem for genomic sequence features.</p>
<p>Bio::FeatureIO is a handler module for the formats in the FeatureIO set (eg, Bio::FeatureIO::GFF). It is the officially sanctioned way of getting at the format objects, which most people should use.</p>
<p>The Bio::FeatureIO system can be thought of like biological file handles. They are attached to filehandles with smart formatting rules (eg, GFF format, or BED format) and can either read or write feature objects (Bio::SeqFeature objects, or more correctly, Bio::FeatureHolderI implementing objects, of which Bio::SeqFeature is one such object). If you want to know what to do with a Bio::SeqFeatureI object, read Bio::SeqFeatureI.</p>
<p>The idea is that you request a stream object for a particular format. All the stream objects have a notion of an internal file that is read from or written to. A particular FeatureIO object instance is configured for either input or output. A specific example of a stream object is the Bio::FeatureIO::gff object.</p>
<p>Each stream object has functions:</p>

<pre>  $stream-&gt;next_feature();
  $stream-&gt;write_feature($feature);
</pre> <h2>SUPPORTED FORMATS</h2>
<pre> name                         module
 -----------------------------------
 BED                          bed.pm
 GFF                          gff.pm
 GTF                          gtf.pm
 InterPro (IPRScan 4.0)  interpro.pm
 PTT (NCBI protein table)     ptt.pm
</pre> <h2>CONSTRUCTORS</h2> <h3>Bio::FeatureIO-&gt;<b>new()</b></h3>
<pre>   $featureIO = Bio::FeatureIO-&gt;new(-file =&gt; 'filename',   -format=&gt;$format);
   $featureIO = Bio::FeatureIO-&gt;new(-fh   =&gt; \*FILEHANDLE, -format=&gt;$format);
   $featureIO = Bio::FeatureIO-&gt;new(-seq  =&gt; $seq,         -format=&gt;$format);
</pre>
<p>The <b>new()</b> class method constructs a new Bio::FeatureIO object. The returned object can be used to retrieve or print Seq objects. <b>new()</b> accepts the following parameters:</p>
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
<dd>You may provide <b>new()</b> with a previously-opened filehandle. For example, to read from STDIN:  <pre>   $featio = Bio::FeatureIO-&gt;new(-fh =&gt; \*STDIN);
    </pre> <p>Note that you must pass filehandles as references to globs.</p> <p>If neither a filehandle nor a filename is specified, then the module will read from the @ARGV array or STDIN, using the familiar &lt;&gt; semantics.</p> <p>A string filehandle is handy if you want to modify the output in the memory, before printing it out. The following program reads in EMBL formatted entries from a file and prints them out in fasta format with some HTML tags:</p>  <pre>  use Bio::FeatureIO;
  use IO::String;
  my $in  = Bio::FeatureIO-&gt;new('-file' =&gt; &quot;my.gff&quot; ,
                            '-format' =&gt; 'EMBL');
  while ( my $f = $in-&gt;next_feature() ) {
      # the output handle is reset for every file
      my $stringio = IO::String-&gt;new($string);
      my $out = Bio::FeatureIO-&gt;new('-fh' =&gt; $stringio,
                                '-format' =&gt; 'gtf');
      # output goes into $string
      $out-&gt;write_feature($f);
      # modify $string
      $string =~ s|(&gt;)(\w+)|$1&lt;font color=&quot;Red&quot;&gt;$2&lt;/font&gt;|g;
      # print into STDOUT
      print $string;
  }
    </pre> </dd> 
<dt>-format</dt> 
<dd>Specify the format of the file. See above for list of supported formats</dd> 
<dt>-flush</dt> 
<dd>By default, all files (or filehandles) opened for writing sequences will be flushed after each <b>write_seq()</b> (making the file immediately usable). If you don't need this facility and would like to marginally improve the efficiency of writing multiple sequences to the same file (or filehandle), pass the -flush option '0' or any other value that evaluates as defined but false:  <pre>  my $f1 = Bio::FeatureIO-&gt;new -file   =&gt; &quot;&lt;a.f1&quot;,
                              -format =&gt; &quot;f1&quot;;
  my $f2 = Bio::FeatureIO-&gt;new -file   =&gt; &quot;&gt;a.f2&quot;,
                              -format =&gt; &quot;f2&quot;,
                              -flush  =&gt; 0; # go as fast as we can!
  while($feature = $f1-&gt;next_feature) { $f2-&gt;write_feature($feature) }
    </pre> </dd>
</dl> <h3>Bio::FeatureIO-&gt;<b>newFh()</b></h3>
<pre>   $fh = Bio::FeatureIO-&gt;newFh(-fh   =&gt; \*FILEHANDLE, -format=&gt;$format);
   $fh = Bio::FeatureIO-&gt;newFh(-format =&gt; $format);
   # etc.
</pre>
<p>This constructor behaves like <b>new()</b>, but returns a tied filehandle rather than a Bio::FeatureIO object. You can read sequences from this object using the familiar &lt;&gt; operator, and write to it using <b>print()</b>. The usual array and $_ semantics work. For example, you can read all sequence objects into an array like this:</p>

<pre>  @features = &lt;$fh&gt;;
</pre>
<p>Other operations, such as <b>read()</b>, <b>sysread()</b>, <b>write()</b>, <b>close()</b>, and <b>printf()</b> are not supported.</p> <h2>OBJECT METHODS</h2>
<p>See below for more detailed summaries. The main methods are:</p>
<dl> 
<dt>next_feature</dt> 
<dd>Fetch the next feature from the stream.</dd> 
<dt>write_feature</dt> 
<dd>Write the specified feature(s) to the stream.</dd> 
<dt>feature_factory</dt> 
<dd>This gets/sets the specific Bio::Factory::FeatureFactoryI</dd>
</dl>
<p>The following methods delegate to the inter</p>
<dl> 
<dt>feature_class</dt> 
<dd>Set the specific Bio::SeqFeatureI class to return</dd> 
<dt>type_features</dt> 
<dd>Boolean flag, ensures the returned features are typed</dd> 
<dt>unflatten_features</dt> 
<dd>Ensure the returned features are unflattened</dd>
</dl> <h3><b>TIEHANDLE()</b>, <b>READLINE()</b>, <b>PRINT()</b></h3>
<p>These provide the tie interface. See perltie for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists.</p>
<p>Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Allen Day</h2>
<p>Email allenday@ucla.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $stream = Bio::FeatureIO-&gt;new(-file =&gt; $filename, -format =&gt; 'Format')
 Function: Returns a new feature stream
 Returns : A Bio::FeatureIO stream initialised with the appropriate format
 Args    : Named parameters:
             -file =&gt; $filename
             -fh =&gt; filehandle to attach to
             -format =&gt; format
</pre> <h3>newFh</h3>
<pre> Title   : newFh
 Usage   : $fh = Bio::FeatureIO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
 Function: does a new() followed by an fh()
 Example : $fh = Bio::FeatureIO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
           $feature = &lt;$fh&gt;;   # read a feature object
           print $fh $feature; # write a feature object
 Returns : filehandle tied to the Bio::FeatureIO::Fh class
 Args    :
</pre>
<p>See Bio::FeatureIO::Fh</p> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function:
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $feature = &lt;$fh&gt;;   # read a feature object
           print $fh $feature; # write a feature object
 Returns : filehandle tied to Bio::FeatureIO class
 Args    : none
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : $feature = stream-&gt;next_feature
 Function: Reads the next feature object from the stream and returns it.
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
 Returns : a Bio::SeqFeatureI feature object
 Args    : none
</pre>
<p>See Bio::Root::RootI, Bio::SeqFeatureI</p> <h3>write_feature</h3>
<pre> Title   : write_feature
 Usage   : $stream-&gt;write_feature($feature)
 Function: writes the $feature object into the stream
 Returns : 1 for success and 0 for error
 Args    : Bio::SeqFeature object
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL FeatureIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre> <h3>seq</h3>
<pre> Title   : seq
 Usage   : $obj-&gt;seq() OR $obj-&gt;seq($newSeq)
 Example :
 Returns : Bio::SeqI object
 Args    : newSeq (optional)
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
 Notes   : See &quot;SUPPORTED FORMATS&quot;
</pre>
