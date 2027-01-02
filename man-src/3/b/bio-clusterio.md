---
title: "Bio::ClusterIO(3)"
name: "bio-clusterio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-clusterio/"
description: "Bio::ClusterIO – Handler for Cluster Formats"
---

<p>Bio::ClusterIO – Handler for Cluster Formats</p> <h2>SYNOPSIS</h2>
<pre><code>  #NB: This example is unigene specific
  use Bio::ClusterIO;
  $stream  = Bio::ClusterIO-&gt;new('-file' =&gt; "Hs.data", 
                                 '-format' =&gt; "unigene");
  # note: we quote -format to keep older perl's from complaining.
  while ( my $in = $stream-&gt;next_cluster() ) {
      print $in-&gt;unigene_id() . "\n";
      while ( my $sequence = $in-&gt;next_seq() ) {
          print $sequence-&gt;accession_number() . "\n";
      }
  }
  # Parsing errors are printed to STDERR.</code></pre><h2>DESCRIPTION</h2>
<p>The ClusterIO module works with the ClusterIO format module to read various cluster formats such as NCBI UniGene.</p> <h2>CONSTRUCTORS</h2> <h3>Bio::ClusterIO-&gt;<b>new()</b></h3>
<pre>   $str = Bio::ClusterIO-&gt;new(-file =&gt; 'filename',
                              -format=&gt;$format);
</pre>
<p>The <b>new()</b> class method constructs a new Bio::ClusterIO object. The returned object can be used to retrieve or print cluster objects. <b>new()</b> accepts the following parameters:</p>
<dl> 
<dt>-file</dt> 
<dd>A file path to be opened for reading.</dd> 
<dt>-format</dt> 
<dd>Specify the format of the file. Supported formats include:  <pre>   unigene              *.data  UniGene build files.
   dbsnp                *.xml   dbSNP XML files
    </pre> <p>If no format is specified and a filename is given, then the module will attempt to deduce it from the filename. If this is unsuccessful, the main UniGene build format is assumed.</p> <p>The format name is case insensitive. 'UNIGENE', 'UniGene' and 'unigene' are all supported, as are dbSNP, dbsnp, and DBSNP</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<p>See below for more detailed summaries. The main methods are:</p> <h3>$cluster = $str-&gt;<b>next_cluster()</b></h3>
<p>Fetch the next cluster from the stream.</p> <h3><b>TIEHANDLE()</b>, <b>READLINE()</b>, <b>PRINT()</b></h3>
<p>These I've left in here because they were in the SeqIO module. Feedback appreciated. There they provide the tie interface. See perltie for more details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Andrew Macgregor</h2>
<p>Email andrew@anatomy.otago.ac.nz</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : Bio::ClusterIO-&gt;new(-file =&gt; $filename, -format =&gt; 'format')
 Function: Returns a new cluster stream
 Returns : A Bio::ClusterIO::Handler initialised with the appropriate format
 Args    : -file =&gt; $filename
           -format =&gt; format
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $stream-&gt;format()
 Function: Get the cluster format
 Returns : cluster format
 Args    : none
</pre> <h3>next_cluster</h3>
<pre> Title   : next_cluster
 Usage   : $cluster = $stream-&gt;next_cluster()
 Function: Reads the next cluster object from the stream and returns it.
 Returns : a L&lt;Bio::ClusterI&gt; compliant object
 Args    : none
</pre> <h3>cluster_factory</h3>
<pre> Title   : cluster_factory
 Usage   : $obj-&gt;cluster_factory($newval)
 Function: Get/set the object factory to use for creating the cluster
           objects.
 Example : 
 Returns : a L&lt;Bio::Factory::ObjectFactoryI&gt; compliant object
 Args    : on set, new value (a L&lt;Bio::Factory::ObjectFactoryI&gt; 
           compliant object or undef, optional)
</pre> <h3>object_factory</h3>
<pre> Title   : object_factory
 Usage   : $obj-&gt;object_factory($newval)
 Function: This is an alias to cluster_factory with a more generic name.
 Example : 
 Returns : a L&lt;Bio::Factory::ObjectFactoryI&gt; compliant object
 Args    : on set, new value (a L&lt;Bio::Factory::ObjectFactoryI&gt; 
           compliant object or undef, optional)
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL ClusterIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Function: guess format based on file suffix
 Example :
 Returns : guessed format of filename (lower case)
 Args    :
 Notes   : formats that _filehandle() will guess include unigene and dbsnp
</pre>
