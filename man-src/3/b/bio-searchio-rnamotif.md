---
title: "Bio::SearchIO::rnamotif(3)"
name: "bio-searchio-rnamotif"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-rnamotif/"
description: "Bio::SearchIO::rnamotif – SearchIO-based RNAMotif parser"
---

<p>Bio::SearchIO::rnamotif – SearchIO-based RNAMotif parser</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not call this module directly. Use Bio::SearchIO.</code></pre><h2>DESCRIPTION</h2>
<p>This is a highly experimental SearchIO-based parser for output from the rnamotif program (one of the programs in the RNAMotif suite). It currently parses only raw rnamotif output for RNAMotif versions 3.0 and above; older versions may work but will not be supported. rmfmt output will not be supported at this time.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Fields</h2>
<p>Email cjfields-at-uiuc-dot-edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO-&gt;new();
 Function: Builds a new Bio::SearchIO::rnamotif object 
 Returns : Bio::SearchIO::rnamotif parser
 Args    : -fh/-file     =&gt; RNAMotif filename
           -format       =&gt; 'rnamotif'
           -model        =&gt; query model (or descriptor, in this case)
           -database     =&gt; database name (default undef)
           -query_acc    =&gt; query accession (default undef)
           -hsp_minscore =&gt; minimum HSP score cutoff
           -hsp_maxscore =&gt; maximum HSP score cutoff
           -symbols      =&gt; hash ref of structure symbols to use
                            (default symbols in %STRUCTURE_SYMBOLS hash)
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $hit = $searchio-&gt;next_result;
 Function: Returns the next Result from a search
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>start_element</h3>
<pre> Title   : start_element
 Usage   : $eventgenerator-&gt;start_element
 Function: Handles a start element event
 Returns : none
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>end_element</h3>
<pre> Title   : start_element
 Usage   : $eventgenerator-&gt;end_element
 Function: Handles an end element event
 Returns : none
 Args    : hashref with at least 2 keys, 'Data' and 'Name'
</pre> <h3>element</h3>
<pre> Title   : element
 Usage   : $eventhandler-&gt;element({'Name' =&gt; $name, 'Data' =&gt; $str});
 Function: Convenience method that calls start_element, characters, end_element
 Returns : none
 Args    : Hash ref with the keys 'Name' and 'Data'
</pre> <h3>element_hash</h3>
<pre> Title   : element
 Usage   : $eventhandler-&gt;element_hash({'Hsp_hit-from' =&gt; $start,
                                        'Hsp_hit-to'   =&gt; $end,
                                        'Hsp_score'    =&gt; $lastscore});
 Function: Convenience method that takes multiple simple data elements and
           maps to appropriate parameters
 Returns : none
 Args    : Hash ref with the mapped key (in %MAPPING) and value
</pre> <h3>characters</h3>
<pre> Title   : characters
 Usage   : $eventgenerator-&gt;characters($str)
 Function: Send a character events
 Returns : none
 Args    : string
</pre> <h3>within_element</h3>
<pre> Title   : within_element
 Usage   : if( $eventgenerator-&gt;within_element($element) ) {}
 Function: Test if we are within a particular element
           This is different than 'in' because within can be tested
           for a whole block.
 Returns : boolean
 Args    : string element name
</pre> <h3>in_element</h3>
<pre> Title   : in_element
 Usage   : if( $eventgenerator-&gt;in_element($element) ) {}
 Function: Test if we are in a particular element
           This is different than 'within' because 'in' only 
           tests its immediate parent.
 Returns : boolean
 Args    : string element name
</pre> <h3>start_document</h3>
<pre> Title   : start_document
 Usage   : $eventgenerator-&gt;start_document
 Function: Handle a start document event
 Returns : none
 Args    : none
</pre> <h3>end_document</h3>
<pre> Title   : end_document
 Usage   : $eventgenerator-&gt;end_document
 Function: Handles an end document event
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : my $count = $searchio-&gt;result_count
 Function: Returns the number of results we have processed
 Returns : integer
 Args    : none
</pre> <h3>descriptor</h3>
<pre> Title   : descriptor
 Usage   : my $descr = $parser-&gt;descriptor();
 Function: Get/Set descriptor name.  Some versions of RNAMotif do not add the
           descriptor name to the output.  This also overrides any name found
           while parsing.
 Returns : String (name of model)
 Args    : [optional] String (name of model)
</pre> <h3>model</h3>
<pre> Title   : model
 Usage   : my $model = $parser-&gt;model();
 Function: Get/Set model; Infernal currently does not output
           the model name (Rfam ID)
 Returns : String (name of model)
 Args    : [optional] String (name of model)
 Note    : this is a synonym for descriptor()
</pre> <h3>database</h3>
<pre> Title   : database
 Usage   : my $database = $parser-&gt;database();
 Function: Get/Set database; Infernal currently does not output
           the database name
 Returns : String (database name)
 Args    : [optional] String (database name)
</pre> <h3>query_accession</h3>
<pre> Title   : query_accession
 Usage   : my $acc = $parser-&gt;query_accession();
 Function: Get/Set query (model) accession; RNAMotif currently does not output
           the accession number
 Returns : String (accession)
 Args    : [optional] String (accession)
</pre> <h3>algorithm_version</h3>
<pre> Title   : algorithm_version
 Usage   : my $ver = $parser-&gt;algorithm_version();
 Function: Get/Set algorithm version (not defined in RNAMotif output)
 Returns : String (accession)
 Args    : [optional] String (accession)
</pre> <h3>hsp_minscore</h3>
<pre> Title   : hsp_minscore
 Usage   : my $cutoff = $parser-&gt;hsp_minscore();
 Function: Get/Set min score cutoff (for generating Hits/HSPs).
 Returns : score (number)
 Args    : [optional] score (number)
 Note    : Cannot be set along with hsp_maxscore()
</pre> <h3>hsp_maxscore</h3>
<pre> Title   : hsp_maxscore
 Usage   : my $cutoff = $parser-&gt;hsp_maxscore();
 Function: Get/Set max score cutoff (for generating Hits/HSPs).
 Returns : score (number)
 Args    : [optional] score (number)
 Note    : Cannot be set along with hsp_minscore()
</pre> <h3>structure_symbols</h3>
<pre> Title   : structure_symbols
 Usage   : my $hashref = $parser-&gt;structure_symbols();
 Function: Get/Set RNA structure symbols
 Returns : Hash ref of delimiters (5' stem, 3' stem, single-strand, etc)
         : default = &lt; (5-prime)
                     &gt; (3-prime)
                     . (single-strand)
                     ? (unknown) 
 Args    : Hash ref of substitute delimiters, using above keys.
</pre> <h3>_motif2meta</h3>
<pre> Title   : _motif2meta
 Usage   : my ($rna, $meta) = $parser-&gt;_motif2meta($str, $descr);
 Function: Creates meta string from sequence and descriptor
 Returns : array of sequence, meta strings
 Args    : Array of string data and descriptor data
 Note: This is currently a quick and simple way of making simple
 RNA structures (stem-loops, helices, etc) from RNAMotif descriptor
 data in the output file.  It does not currently work with pseudoknots,
 triplets, G-quartets, or other more complex RNA structural motifs.
</pre>
