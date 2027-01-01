---
title: "Bio::AlignIO::Handler::GenericAlignHandler(3)"
name: "bio-alignio-handler-genericalignhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-alignio-handler-genericalignhandler/"
description: "Bio::AlignIO::Handler::GenericAlignHandler – Bio::HandlerI-based generic data handler class for alignment-based data"
---

<p>Bio::AlignIO::Handler::GenericAlignHandler – Bio::HandlerI-based generic data handler class for alignment-based data</p> <h2>SYNOPSIS</h2>
<pre><code>  # MyHandler is a GenericAlignHandler object.
  # inside a parser (driver) constructor....
  $self-&gt;alignhandler($handler || MyHandler-&gt;new(-format =&gt; 'stockholm'));
  # in next_aln() in driver...
  $hobj = $self-&gt;alignhandler();
  # roll data up into hashref chunks, pass off into Handler for processing...
  $hobj-&gt;data_handler($data);
  # or retrieve Handler methods and pass data directly to Handler methods...
  my $hmeth = $hobj-&gt;handler_methods;
  if ($hmeth-&gt;{ $data-&gt;{NAME} }) {
      my $mth = $hmeth-&gt;{ $data-&gt;{NAME} };
      $hobj-&gt;$mth($data);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is an experimental implementation of a alignment-based HandlerBaseI parser and may change over time. It is possible that the way handler methods are set up will change over development to allow more flexibility.</p>
<p>Standard Developer caveats:</p>
<p>Here thar be dragoons...</p>
<p>Consider yourself warned!</p> <h3>NOTES</h3>
<p>As in the SeqIO Handler object (still in development), data is passed in as chunks. The Annotation and SeqFeatures are essentially the same as the SeqIO parser; the significant difference is that data hash being passed could pertain to either the alignment or to a specific sequence, so an extra tag may be needed to disambiguate between the two in some cases. Here I use the ALIGNMENT tag as a boolean flag: it must be present and set to 0 for the data to be tagged for Bio::LocatableSeq or similar (in all other cases it is assumed to be for the alignment). In some cases this will not matter (the actual sequence data, for instance) but it is highly recommended adding this tag in to prevent possible ambiguities.</p>
<p>This is the current Annotation data chunk (via Data::Dumper):</p>

<pre>  $VAR1 = {
            'NAME' =&gt; 'REFERENCE',
            'DATA' =&gt; '1  (bases 1 to 10001)'
            'AUTHORS' =&gt; 'International Human Genome Sequencing Consortium.'
            'TITLE' =&gt; 'The DNA sequence of Homo sapiens'
            'JOURNAL' =&gt; 'Unpublished (2003)'
            'ALIGNMENT' =&gt; 1,
          };
</pre>
<p>In the case of LocatableSeqs, one can pass them in as follows for simplicity (note the block line):</p>

<pre>  $VAR1 = {
            'NAME' =&gt; 'SEQUENCE', 
            'BLOCK_LINE' =&gt; 0,
            'NSE' =&gt; 'Q7WNI7_BORBR/113-292',
            'ALPHABET' =&gt; 'protein',
            'DATA' =&gt; 'VALILGVYRRL...CYVNREM..RAG....QW',
            'ALIGNMENT' =&gt; 0            
          };
</pre>
<p>This can be done as the parser parses each block instead of parsing all the blocks and then passing them in one at a time; the handler will store the sequence data by the block line in an internal hash, concatenating them along the way. This behaviour is b/c the alignment building step requires that the sequence be checked for start/end/strand, possible meta sequence, optional accession, etc.</p>
<p>Similarly, a Meta sequence line can be passed in as follows:</p>

<pre>  $VAR1 = {
            'NAME' =&gt; 'NAMED_META',
            'BLOCK_LINE' =&gt; 0,
            'NSE' =&gt; 'Q7WNI7_BORBR/113-292',
            'META_KEY' =&gt; 'pAS',
            'DATA' =&gt; '................................',
            'ALIGNMENT' =&gt; 0
          };
</pre>
<p>The meta sequence will be checked against the NSE for the block position and stored based on the meta tag. A meta sequence does not have to correspond to a real sequence. At this time, unique meta sequence tags must be used for each sequence or they will be overwritten (this may change).</p>
<p>An alignment consensus string:</p>

<pre>  $VAR1 = {
            'NAME' =&gt; 'CONSENSUS',
            'DATA' =&gt; 'VALILGVYRRL...CYVNREM..RAG....QW',
            'ALIGNMENT' =&gt; 1
          };
</pre>
<p>A consensus meta sequence:</p>

<pre>  $VAR1 = {
            'NAME' =&gt; 'CONSENSUS_META',
            'META_KEY' =&gt; 'pAS',
            'DATA' =&gt; '................................',
            'ALIGNMENT' =&gt; 1
          };
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Fields</h2>
<p>Email cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   :  new
 Usage   :  
 Function:  
 Returns :  
 Args    :  -format    Sequence format to be mapped for handler methods
            -builder   Bio::Seq::SeqBuilder object (normally defined in
                       SequenceStreamI object implementation constructor)
 Throws  :  On undefined '-format' sequence format parameter
 Note    :  Still under heavy development
</pre> <h2>Bio::HandlerBaseI implementing methods</h2> <h3>handler_methods</h3>
<pre> Title   :  handler_methods
 Usage   :  $handler-&gt;handler_methods('GenBank')
            %handlers = $handler-&gt;handler_methods();
 Function:  Retrieve the handler methods used for the current format() in
            the handler.  This assumes the handler methods are already
            described in the HandlerI-implementing class.
 Returns :  a hash reference with the data type handled and the code ref
            associated with it.
 Args    :  [optional] String representing the sequence format.  If set here
            this will also set sequence_format()
 Throws  :  On unimplemented sequence format in %HANDLERS
</pre> <h3>data_handler</h3>
<pre> Title   :  data_handler
 Usage   :  $handler-&gt;data_handler($data)
 Function:  Centralized method which accepts all data chunks, then distributes
            to the appropriate methods for processing based on the chunk name
            from within the HandlerBaseI object.
            One can also use 
 Returns :  None
 Args    :  an hash ref containing a data chunk.
</pre> <h3>reset_parameters</h3>
<pre> Title   :  reset_parameters
 Usage   :  $handler-&gt;reset_parameters()
 Function:  Resets the internal cache of data (normally object parameters for
            a builder or factory)
 Returns :  None
 Args    :  None
</pre> <h3>format</h3>
<pre> Title   :  format
 Usage   :  $handler-&gt;format('GenBank')
 Function:  Get/Set the format for the report/record being parsed. This can be
            used to set handlers in classes which are capable of processing
            similar data chunks from multiple driver modules.
 Returns :  String with the sequence format
 Args    :  [optional] String with the sequence format
 Note    :  The format may be used to set the handlers (as in the
            current GenericRichSeqHandler implementation)
</pre> <h3>get_params</h3>
<pre> Title   :  get_params
 Usage   :  $handler-&gt;get_params('-species')
 Function:  Convenience method used to retrieve the specified
            parameters from the internal parameter cache
 Returns :  Hash ref containing parameters requested and data as
            key-value pairs.  Note that some parameter values may be 
            objects, arrays, etc.
 Args    :  List (array) representing the parameters requested
</pre> <h3>set_params</h3>
<pre> Title   :  set_params
 Usage   :  $handler-&gt;set_param({'-seqs' =&gt; $seqs})
 Function:  Convenience method used to set specific parameters
 Returns :  None
 Args    :  Hash ref containing the data to be passed as key-value pairs
</pre> <h2>Methods unique to this implementation</h2> <h3>build_alignment</h3>
<pre> Title   :  build_alignment
 Usage   :  
 Function:  
 Returns :  a Bio::SimpleAlign
 Args    :
 Throws  :
 Note    :  This may be replaced by a Builder object at some point
</pre> <h3>annotation_collection</h3>
<pre> Title   :  annotation_collection
 Usage   :  
 Function:  
 Returns :  
 Args    :
 Throws  :
 Note    :
</pre> <h3>seq_annotation_collection</h3>
<pre> Title   :  seq_annotation_collection
 Usage   :  
 Function:  
 Returns :  
 Args    :
 Throws  :
 Note    :
</pre> <h3>process_seqs</h3>
<pre> Title   :  process_seqs
 Usage   :  $handler-&gt;process_seqs;
 Function:  checks internal sequences to ensure they are converted over
            to the proper Bio::AlignI-compatible sequence class
 Returns :  1 if successful
 Args    :  none
</pre>
