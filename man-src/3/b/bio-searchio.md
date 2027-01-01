---
title: "Bio::SearchIO(3)"
name: "bio-searchio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio/"
description: "Bio::SearchIO – Driver for parsing Sequence Database Searches (BLAST, FASTA, ...)"
---

<p>Bio::SearchIO – Driver for parsing Sequence Database Searches (BLAST, FASTA, ...)</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::SearchIO;
   # format can be 'fasta', 'blast', 'exonerate', ...
   my $searchio = Bio::SearchIO-&gt;new( -format =&gt; 'blastxml',
                                     -file   =&gt; 'blastout.xml' );
   while ( my $result = $searchio-&gt;next_result() ) {
       while( my $hit = $result-&gt;next_hit ) {
        # process the Bio::Search::Hit::HitI object
           while( my $hsp = $hit-&gt;next_hsp ) {
            # process the Bio::Search::HSP::HSPI object
           }
       }
   }</code></pre><h2>DESCRIPTION</h2>
<p>This is a driver for instantiating a parser for report files from sequence database searches. This object serves as a wrapper for the format parsers in Bio::SearchIO::* - you should not need to ever use those format parsers directly. (For people used to the SeqIO system it, we are deliberately using the same pattern).</p>
<p>Once you get a SearchIO object, calling <b>next_result()</b> gives you back a Bio::Search::Result::ResultI compliant object, which is an object that represents one Blast/Fasta/HMMER whatever report.</p>
<p>A list of module names and formats is below:</p>

<pre>  blast      BLAST (WUBLAST, NCBIBLAST,bl2seq)
  fasta      FASTA -m9 and -m0
  blasttable BLAST -m9 or -m8 output (both NCBI and WUBLAST tabular)
  megablast  MEGABLAST
  psl        UCSC PSL format
  waba       WABA output
  axt        AXT format
  sim4       Sim4
  hmmer      HMMER2 hmmpfam and hmmsearch or HMMER3 hmmscan and hmmsearch
  exonerate  Exonerate CIGAR and VULGAR format
  blastxml   NCBI BLAST XML
  wise       Genewise -genesf format
</pre>
<p>Also see the SearchIO HOWTO: http://bioperl.org/howtos/SearchIO_HOWTO.html</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich &amp; Steve Chervitz</h2>
<p>Email jason-at-bioperl.org Email sac-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO-&gt;new();
 Function: Builds a new Bio::SearchIO object
 Returns : Bio::SearchIO initialized with the correct format
 Args    : -file           =&gt; $filename
           -format         =&gt; format
           -fh             =&gt; filehandle to attach to
           -result_factory =&gt; object implementing Bio::Factory::ObjectFactoryI
           -hit_factory    =&gt; object implementing Bio::Factory::ObjectFactoryI
           -hsp_factory    =&gt; object implementing Bio::Factory::ObjectFactoryI
           -writer         =&gt; object implementing Bio::SearchIO::SearchWriterI
           -output_format  =&gt; output format, which will dynamically load writer
           -inclusion_threshold =&gt; e-value threshold for inclusion in the
                                   PSI-BLAST score matrix model
           -signif         =&gt; float or scientific notation number to be used
                              as a P- or Expect value cutoff
           -check_all_hits =&gt; boolean. Check all hits for significance against
                              significance criteria.  Default = false.
                              If false, stops processing hits after the first
                              non-significant hit or the first hit that fails
                              the hit_filter call. This speeds parsing,
                              taking advantage of the fact that the hits are
                              processed in the order they appear in the report.
           -min_query_len  =&gt; integer to be used as a minimum for query sequence
                              length. Reports with query sequences below this
                              length will not be processed.
                              default = no minimum length.
           -best           =&gt; boolean. Only process the best hit of each report;
                              default = false.
</pre>
<p>See Bio::Factory::ObjectFactoryI, Bio::SearchIO::SearchWriterI</p>
<p>Any factory objects in the arguments are passed along to the SearchResultEventBuilder object which holds these factories and sets default ones if none are supplied as arguments.</p> <h3>newFh</h3>
<pre> Title   : newFh
 Usage   : $fh = Bio::SearchIO-&gt;newFh(-file=&gt;$filename,
                                      -format=&gt;'Format')
 Function: does a new() followed by an fh()
 Example : $fh = Bio::SearchIO-&gt;newFh(-file=&gt;$filename,
                                      -format=&gt;'Format')
           $result = &lt;$fh&gt;;   # read a ResultI object
           print $fh $result; # write a ResultI object
 Returns : filehandle tied to the Bio::SearchIO::Fh class
 Args    :
</pre> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function:
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $result = &lt;$fh&gt;;     # read a ResultI object
           print $fh $result;   # write a ResultI object
 Returns : filehandle tied to the Bio::SearchIO::Fh class
 Args    :
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $obj-&gt;format()
 Function: Get the search format
 Returns : search format
 Args    : none
</pre> <h3>attach_EventHandler</h3>
<pre> Title   : attach_EventHandler
 Usage   : $parser-&gt;attatch_EventHandler($handler)
 Function: Adds an event handler to listen for events
 Returns : none
 Args    : Bio::SearchIO::EventHandlerI
</pre>
<p>See Bio::SearchIO::EventHandlerI</p> <h3>_eventHandler</h3>
<pre> Title   : _eventHandler
 Usage   : private
 Function: Get the EventHandler
 Returns : Bio::SearchIO::EventHandlerI
 Args    : none
</pre>
<p>See Bio::SearchIO::EventHandlerI</p> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : $result = stream-&gt;next_result
 Function: Reads the next ResultI object from the stream and returns it.
           Certain driver modules may encounter entries in the stream that
           are either misformatted or that use syntax not yet understood
           by the driver. If such an incident is recoverable, e.g., by
           dismissing a feature of a feature table or some other non-mandatory
           part of an entry, the driver will issue a warning. In the case
           of a non-recoverable situation an exception will be thrown.
           Do not assume that you can resume parsing the same stream after
           catching the exception. Note that you can always turn recoverable
           errors into exceptions by calling $stream-&gt;verbose(2) (see
           Bio::Root::RootI POD page).
 Returns : A Bio::Search::Result::ResultI object
 Args    : n/a
</pre>
<p>See Bio::Root::RootI</p> <h3>write_result</h3>
<pre> Title   : write_result
 Usage   : $stream-&gt;write_result($result_result, @other_args)
 Function: Writes data from the $result_result object into the stream.
         : Delegates to the to_string() method of the associated
         : WriterI object.
 Returns : 1 for success and 0 for error
 Args    : Bio::Search:Result::ResultI object,
         : plus any other arguments for the Writer
 Throws  : Bio::Root::Exception if a Writer has not been set.
</pre>
<p>See Bio::Root::Exception</p> <h3>write_report</h3>
<pre> Title   : write_report
 Usage   : $stream-&gt;write_report(SearchIO stream, @other_args)
 Function: Writes data directly from the SearchIO stream object into the
         : writer.  This is mainly useful if one has multiple ResultI objects
         : in a SearchIO stream and you don't want to reiterate header/footer
         : between each call.
 Returns : 1 for success and 0 for error
 Args    : Bio::SearchIO stream object,
         : plus any other arguments for the Writer
 Throws  : Bio::Root::Exception if a Writer has not been set.
</pre>
<p>See Bio::Root::Exception</p> <h3>writer</h3>
<pre> Title   : writer
 Usage   : $writer = $stream-&gt;writer;
 Function: Sets/Gets a SearchWriterI object to be used for this searchIO.
 Returns : 1 for success and 0 for error
 Args    : Bio::SearchIO::SearchWriterI object (when setting)
 Throws  : Bio::Root::Exception if a non-Bio::SearchIO::SearchWriterI object
           is passed in.
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : $num = $stream-&gt;result_count;
 Function: Gets the number of Blast results that have been successfully parsed
           at the point of the method call.  This is not the total # of results
           in the file.
 Returns : integer
 Args    : none
 Throws  : none
</pre> <h3>inclusion_threshold</h3>
<pre> Title   : inclusion_threshold
 Usage   : my $incl_thresh = $isreb-&gt;inclusion_threshold;
         : $isreb-&gt;inclusion_threshold(1e-5);
 Function: Get/Set the e-value threshold for inclusion in the PSI-BLAST
           score matrix model (blastpgp) that was used for generating the reports
           being parsed.
 Returns : number (real)
           Default value: $Bio::SearchIO::IteratedSearchResultEventBuilder::DEFAULT_INCLUSION_THRESHOLD
 Args    : number (real)  (e.g., 0.0001 or 1e-4 )
</pre> <h3>max_significance</h3>
<pre> Usage     : $obj-&gt;max_significance();
 Purpose   : Set/Get the P or Expect value used as significance screening cutoff.
             This is the value of the -signif parameter supplied to new().
             Hits with P or E-value above this are skipped.
 Returns   : Scientific notation number with this format: 1.0e-05.
 Argument  : Scientific notation number or float (when setting)
 Comments  : Screening of significant hits uses the data provided on the
           : description line. For NCBI BLAST1 and WU-BLAST, this data
           : is P-value. for NCBI BLAST2 it is an Expect value.
</pre> <h3>signif</h3>
<p>Synonym for <b>max_significance()</b></p> <h3>min_score</h3>
<pre> Usage     : $obj-&gt;min_score();
 Purpose   : Set/Get the Blast score used as screening cutoff.
             This is the value of the -score parameter supplied to new().
             Hits with scores below this are skipped.
 Returns   : Integer or scientific notation number.
 Argument  : Integer or scientific notation number (when setting)
 Comments  : Screening of significant hits uses the data provided on the
           : description line.
</pre> <h3>min_query_length</h3>
<pre> Usage     : $obj-&gt;min_query_length();
 Purpose   : Gets the query sequence length used as screening criteria.
             This is the value of the -min_query_len parameter supplied to new().
             Hits with sequence length below this are skipped.
 Returns   : Integer
 Argument  : n/a
</pre> <h3>best_hit_only</h3>
<pre> Title     : best_hit_only
 Usage     : print &quot;only getting best hit.\n&quot; if $obj-&gt;best_hit_only;
 Purpose   : Set/Get the indicator for whether or not to process only
           : the best BlastHit.
 Returns   : Boolean (1 | 0)
 Argument  : Boolean (1 | 0) (when setting)
</pre> <h3>check_all_hits</h3>
<pre> Title     : check_all_hits
 Usage     : print &quot;checking all hits.\n&quot; if $obj-&gt;check_all_hits;
 Purpose   : Set/Get the indicator for whether or not to process all hits.
           : If false, the parser will stop processing hits after the
           : the first non-significance hit or the first hit that fails
           : any hit filter.
 Returns   : Boolean (1 | 0)
 Argument  : Boolean (1 | 0) (when setting)
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL SearchIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre> <h3>_get_seq_identifiers</h3>
<pre> Title   : _get_seq_identifiers
 Usage   : my ($gi, $acc,$ver) = &amp;_get_seq_identifiers($id)
 Function: Private function to get the gi, accession, version data
           for an ID (if it is in NCBI format)
 Returns : 3-pule of gi, accession, version
 Args    : ID string to process (NCBI format)
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Function:
 Example :
 Returns : guessed format of filename (lower case)
 Args    :
</pre>
