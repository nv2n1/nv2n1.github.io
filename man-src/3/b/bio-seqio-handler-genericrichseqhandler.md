---
title: "Bio::SeqIO::Handler::GenericRichSeqHandler(3)"
name: "bio-seqio-handler-genericrichseqhandler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-handler-genericrichseqhandler/"
description: "Bio::SeqIO::Handler::GenericRichSeqHandler – Bio::HandlerI-based data handler for GenBank/EMBL/UniProt (and other) sequence data"
---

<p>Bio::SeqIO::Handler::GenericRichSeqHandler – Bio::HandlerI-based data handler for GenBank/EMBL/UniProt (and other) sequence data</p> <h2>SYNOPSIS</h2>
<pre><code>  # MyHandler is a GenericRichSeqHandler object.
  # inside a parser (driver) constructor....
  $self-&gt;seq_handler($handler || MyHandler-&gt;new(-format =&gt; 'genbank'));
  # in next_seq() in driver...
  $hobj = $self-&gt;seqhandler();
  # roll data up into hashref chunks, pass off into Handler for processing...
  $hobj-&gt;data_handler($data);
  # or retrieve Handler methods and pass data directly to Handler methods...
  my $hmeth = $hobj-&gt;handler_methods;
  if ($hmeth-&gt;{ $data-&gt;{NAME} }) {
      my $mth = $hmeth-&gt;{ $data-&gt;{NAME} };
      $hobj-&gt;$mth($data);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is an experimental implementation of a sequence-based HandlerBaseI parser and may change over time. It is possible (nay, likely) that the way handler methods are set up will change over development to allow more flexibility. Release pumpkins, please do not add this to a release until the API has settled. It is also likely that <b>write_seq()</b> will not work properly for some data.</p>
<p>Standard Developer caveats:</p>
<p>Do not use for production purposes. Not responsible for destroying (your data|computer|world). Do not stare directly at GenericRichSeqHandler. If GenericRichSeqHandler glows, back slowly away and call for help.</p>
<p>Consider yourself warned!</p>
<p>This class acts as a demonstration on how to handle similar data chunks derived from Bio::SeqIO::gbdriver, Bio::SeqIO::embldriver, and Bio::SeqIO::swissdriver using similar (or the same) handler methods.</p>
<p>The modules currently pass all previous tests in t/genbank.t, t/embl.t, and t/swiss.t yet all use the same handler methods (the collected tests for handlers can be found in t/Handler.t). Some tweaking of the methods themselves is probably in order over the long run to ensure that data is consistently handled for each parser. Round-trip tests are probably in order here...</p>
<p>Though a Bio::Seq::SeqBuilder is employed for building sequence objects no bypassing of data based on builder slots has been implemented (yet); this is planned in the near future.</p>
<p>As a reminder: this is the current Annotation data chunk (via Data::Dumper):</p>

<pre>  $VAR1 = {
            'NAME' =&gt; 'REFERENCE',
            'DATA' =&gt; '1  (bases 1 to 10001)'
            'AUTHORS' =&gt; 'International Human Genome Sequencing Consortium.'
            'TITLE' =&gt; 'The DNA sequence of Homo sapiens'
            'JOURNAL' =&gt; 'Unpublished (2003)'
          };
  ...
</pre>
<p>This is the current SeqFeature data chunk (again via Data::Dumper):</p>

<pre>  $VAR1 = {
            'mol_type' =&gt; 'genomic DNA',
            'LOCATION' =&gt; '&lt;1..&gt;10001',
            'NAME' =&gt; 'FEATURES',
            'FEATURE_KEY' =&gt; 'source',
            'note' =&gt; 'Accession AL451081 sequenced by The Sanger Centre',
            'db_xref' =&gt; 'taxon:9606',
            'clone' =&gt; 'RP11-302I18',
            'organism' =&gt; 'Homo sapiens'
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
 Usage   :  $handler-&gt;set_param({'-species')
 Function:  Convenience method used to set specific parameters
 Returns :  None
 Args    :  Hash ref containing the data to be passed as key-value pairs
</pre> <h2>Methods unique to this implementation</h2> <h3>seqbuilder</h3>
<pre> Title   :  seqbuilder
 Usage   :  
 Function:  
 Returns :  
 Args    :
 Throws  :
 Note    :
</pre> <h3>build_sequence</h3>
<pre> Title   :  build_sequence
 Usage   :  
 Function:  
 Returns :  
 Args    :
 Throws  :
 Note    :
</pre> <h3>location_factory</h3>
<pre> Title   :  location_factory
 Usage   :  
 Function:  
 Returns :  
 Args    :
 Throws  :
 Note    :
</pre> <h3>annotation_collection</h3>
<pre> Title   :  annotation_collection
 Usage   :  
 Function:  
 Returns :  
 Args    :
 Throws  :
 Note    :
</pre>
