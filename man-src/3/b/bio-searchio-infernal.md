---
title: "Bio::SearchIO::infernal(3)"
name: "bio-searchio-infernal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-infernal/"
description: "Bio::SearchIO::infernal – SearchIO-based Infernal parser"
---

<p>Bio::SearchIO::infernal – SearchIO-based Infernal parser</p> <h2>SYNOPSIS</h2>
<pre><code>  my $parser = Bio::SearchIO-&gt;new(-format =&gt; 'infernal',
                                  -file =&gt; 'purine.inf');
  while( my $result = $parser-&gt;next_result ) {
        # general result info, such as model used, Infernal version
        while( my $hit = $result-&gt;next_hit ) {
            while( my $hsp = $hit-&gt;next_hsp ) {
                # ...
            }
        }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a SearchIO-based parser for Infernal output from the cmsearch program. It currently parses cmsearch output for Infernal versions 0.7-1.1; older versions may work but will not be supported.</p>
<p>The latest version of Infernal is 1.1. The output has changed substantially relative to version 1.0. Versions 1.x are stable releases (and output has stabilized) therefore it is highly recommended that users upgrade to using the latest Infernal release. Support for the older pre-v.1 developer releases will be dropped for future core 1.6 releases.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email cjfields-at-uiuc-dot-edu</p> <h2>CONTRIBUTORS</h2>
<pre>  Jeffrey Barrick, Michigan State University
  Paul Cantalupo, University of Pittsburgh
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::infernal-&gt;new();
 Function: Builds a new Bio::SearchIO::infernal object 
 Returns : Bio::SearchIO::infernal
 Args    : -fh/-file      =&gt; cmsearch (infernal) filename
           -format        =&gt; 'infernal'
           -model         =&gt; query model (Rfam ID) (default undef)
           -database      =&gt; database name (default undef)
           -query_acc     =&gt; query accession, eg. Rfam accession RF####
           -query_desc    =&gt; query description, eg. Rfam description
           -hsp_minscore  =&gt; minimum HSP score cutoff
           -convert_meta  =&gt; boolean, set to convert meta string to simple WUSS format
           -symbols       =&gt; hash ref of structure symbols to use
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
</pre> <h3>model</h3>
<pre> Title   : model
 Usage   : my $model = $parser-&gt;model();
 Function: Get/Set model; Infernal currently does not output
           the model name (Rfam ID)
 Returns : String (name of model)
 Args    : [optional] String (name of model)
</pre> <h3>database</h3>
<pre> Title   : database
 Usage   : my $database = $parser-&gt;database();
 Function: Get/Set database; pre-v.1 versions of Infernal do not output
           the database name
 Returns : String (database name)
 Args    : [optional] String (database name)
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $algorithm = $parser-&gt;algorithm();
 Function: Get/Set algorithm; pre-v.1 versions of Infernal do not output
           the algorithm name
 Returns : String (algorithm name)
 Args    : [optional] String (algorithm name)
</pre> <h3>query_accession</h3>
<pre> Title   : query_accession
 Usage   : my $acc = $parser-&gt;query_accession();
 Function: Get/Set query (model) accession; pre-v1.1 Infernal does not output
           the accession number (Rfam accession #)
 Returns : String (accession)
 Args    : [optional] String (accession)
</pre> <h3>query_description</h3>
<pre> Title   : query_description
 Usage   : my $acc = $parser-&gt;query_description();
 Function: Get/Set query (model) description; pre-v1.1 Infernal does not output
           the Rfam description
 Returns : String (description)
 Args    : [optional] String (description)
</pre> <h3>hsp_minscore</h3>
<pre> Title   : hsp_minscore
 Usage   : my $cutoff = $parser-&gt;hsp_minscore();
 Function: Get/Set min bit score cutoff (for generating Hits/HSPs)
 Returns : score (number)
 Args    : [optional] score (number)
</pre> <h3>convert_meta</h3>
<pre> Title   : convert_meta
 Usage   : $parser-&gt;convert_meta(1);
 Function: Get/Set boolean flag for converting Infernal WUSS format
           to a simple bracketed format (simple WUSS by default) 
 Returns : boolean flag (TRUE or FALSE)
 Args    : [optional] boolean (eval's to TRUE or FALSE)
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $parser-&gt;version();
 Function: Set the Infernal cmsearch version
 Returns : version
 Args    : [optional] version
</pre> <h3>structure_symbols</h3>
<pre> Title   : structure_symbols
 Usage   : my $hashref = $parser-&gt;structure_symbols();
 Function: Get/Set RNA structure symbols
 Returns : Hash ref of delimiters (5' stem, 3' stem, single-strand, etc)
         : default = &lt; (5-prime)
                     &gt; (3-prime)
                     : (single-strand)
                     ? (unknown)
                     . (gap)
 Args    : Hash ref of substitute delimiters, using above keys.
</pre> <h3>simple_meta</h3>
<pre> Title   : simple_meta
 Usage   : my $string = $parser-&gt;simple_meta($str);
 Function: converts more complex WUSS meta format into simple bracket format
           using symbols defined in structure_symbols()
 Returns : converted string
 Args    : [required] string to convert
 Note    : This is a very simple conversion method to get simple bracketed
           format from Infernal data.  If the convert_meta() flag is set,
           this is the method used to convert the strings.
</pre>
