---
title: "Bio::HandlerBaseI(3)"
name: "bio-handlerbasei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-handlerbasei/"
description: "Bio::HandlerBaseI – Interface class for handler methods which interact with any event-driven parsers (drivers)."
---

<p>Bio::HandlerBaseI – Interface class for handler methods which interact with any event-driven parsers (drivers).</p> <h2>SYNOPSIS</h2>
<pre><code>  # MyHandler is a Bio::HandlerBaseI-derived class for dealing with GenBank
  # sequence data, derived from a GenBank event-driven parser
  # inside a parser (driver) constructor
  $self-&gt;seqhandler($handler || MyHandler-&gt;new(-format =&gt; 'genbank'));
  # in the driver parsing method ( such as next_seq() ) ...
  $handler = $self-&gt;seqhandler();
  # roll data up into hashref chunks, pass off into Handler for processing...
  $hobj-&gt;data_handler($data);
  # or retrieve Handler methods and pass data directly to Handler methods
  my $hmeth = $hobj-&gt;handler_methods;
  if ($hmeth-&gt;{ $data-&gt;{NAME} }) {
      my $mth = $hmeth-&gt;{ $data-&gt;{NAME} }; # code ref
      $hobj-&gt;$mth($data);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes simple class methods used for processing data from an event-based parser (a driver). This is similar in theme to an XML SAX-based driver but differs in that one can optionally pass related data semi-intelligently as chunks (defined in a hash reference) vs. passing as single data elements in a stream. For instance, any reference-related and species-related data as well as individual sequence features could be passed as chunks of data to be processed in part or as a whole (from Data::Dumper output):</p>
<p>Annotation Data (References):</p>

<pre>  $VAR1 = {
          'NAME' =&gt; 'REFERENCE',
          'DATA' =&gt; '1  (bases 1 to 10001)'
          'AUTHORS' =&gt; 'International Human Genome Sequencing Consortium.'
          'TITLE' =&gt; 'The DNA sequence of Homo sapiens'
          'JOURNAL' =&gt; 'Unpublished (2003)'
          };
</pre>
<p>Sequence features (source seqfeature):</p>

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
</pre>
<p>These would be 'handled' accordingly by methods specified in a HandlerI-based class. The data in a chunk is intentionally left vague here since this may vary from implementation to implementation and can be somewhat open to interpretation. A data chunk in a sequence record, for instance, will be different than a data chunk in a BLAST report. This also allows one the flexibility to pass data as more XML-like small bits, as huge chunks, or even as indexed locations in a file (such as when using a &quot;pull&quot; parser, like a Bio::PullParserI).</p>
<p>For an sequence-based implementation see Bio::SeqIO::RichSeq::GenericRichSeqHandler, which handles any GenBank, UniProt, and EMBL data from their respective driver modules (Bio::SeqIO::gbdriver, Bio::SeqIO::swissdriver, and Bio::SeqIO::embldriver).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>data_handler</h3>
<pre> Title   :  data_handler
 Usage   :  $handler-&gt;data_handler($data)
 Function:  Centralized method which accepts all data chunks, then distributes
            to the appropriate methods for processing based on the chunk name
            from within the HandlerBaseI object.
            One can also use
 Returns :  None
 Args    :  an hash ref containing a data chunk.
</pre> <h3>handler_methods</h3>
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
</pre> <h3>format</h3>
<pre> Title   :  format
 Usage   :  $handler-&gt;format('GenBank')
            $handler-&gt;format('BLAST')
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
 Usage   :  $handler-&gt;set_params({
                                '-species' =&gt; $species,
                                '-accession_number' =&gt; $acc
                                });
 Function:  Convenience method used to set specific parameters
 Returns :  None
 Args    :  Hash ref containing the data to be passed as key-value pairs
</pre> <h3>reset_parameters</h3>
<pre> Title   :  reset_parameters
 Usage   :  $handler-&gt;reset_parameters()
 Function:  Resets the internal cache of data (normally object parameters for
            a builder or factory)
 Returns :  None
 Args    :  None
</pre>
