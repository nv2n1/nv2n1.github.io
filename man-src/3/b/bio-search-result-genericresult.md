---
title: "Bio::Search::Result::GenericResult(3)"
name: "bio-search-result-genericresult"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-genericresult/"
description: "Bio::Search::Result::GenericResult – Generic Implementation of Bio::Search::Result::ResultI interface applicable to most search results."
---

<p>Bio::Search::Result::GenericResult – Generic Implementation of Bio::Search::Result::ResultI interface applicable to most search results.</p> <h2>SYNOPSIS</h2>
<pre><code>    # typically one gets Results from a SearchIO stream
    use Bio::SearchIO;
    my $io = Bio::SearchIO-&gt;new(-format =&gt; 'blast',
                                -file   =&gt; 't/data/HUMBETGLOA.tblastx');
    while( my $result = $io-&gt;next_result ) {
        # process all search results within the input stream
        while( my $hit = $result-&gt;next_hit ) {  
            # insert code here for hit processing
        }
    }
    use Bio::Search::Result::GenericResult;
    my @hits = (); # would be a list of Bio::Search::Hit::HitI objects
    # typically these are created from a Bio::SearchIO stream
    my $result = Bio::Search::Result::GenericResult-&gt;new
        ( -query_name        =&gt; 'HUMBETGLOA',
          -query_accession   =&gt; ''
          -query_description =&gt; 'Human haplotype C4 beta-globin gene, complete cds.'
          -query_length      =&gt; 3002
          -database_name     =&gt; 'ecoli.aa'
          -database_letters  =&gt; 4662239,
          -database_entries  =&gt; 400,
          -parameters        =&gt; { 'e' =&gt; '0.001' },
          -statistics        =&gt; { 'kappa' =&gt; 0.731 },
          -algorithm         =&gt; 'blastp',
          -algorithm_version =&gt; '2.1.2',
          );
    my $id = $result-&gt;query_name();
    my $desc = $result-&gt;query_description();
    my $name = $result-&gt;database_name();
    my $size = $result-&gt;database_letters();
    my $num_entries = $result-&gt;database_entries();
    my $gap_ext = $result-&gt;get_parameter('e');
    my @params = $result-&gt;available_parameters;
    my $kappa = $result-&gt;get_statistic('kappa');
    my @statnames = $result-&gt;available_statistics;</code></pre><p># TODO: Show how to configure a SearchIO stream so that it generates # GenericResult objects.</p><h2>DESCRIPTION</h2>
<p>This object is an implementation of the Bio::Search::Result::ResultI interface and provides a generic place to store results from a sequence database search.</p>
<p>Unless you're writing a parser, you won't ever need to create a GenericResult or any other ResultI-implementing object. If you use the SearchIO system, ResultI objects are created automatically from a SearchIO stream which returns Bio::Search::Result::ResultI objects.</p>
<p>For documentation on what you can do with GenericResult (and other ResultI objects), please see the API documentation in Bio::Search::Result::ResultI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich and Steve Chervitz</h2>
<p>Email jason@bioperl.org Email sac@bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Result::GenericResult-&gt;new();
 Function: Builds a new Bio::Search::Result::GenericResult object 
 Returns : Bio::Search::Result::GenericResult
 Args    : -query_name        =&gt; Name of query Sequence
           -query_accession   =&gt; Query accession number (if available)
           -query_description =&gt; Description of query sequence
           -query_length      =&gt; Length of query sequence
           -database_name     =&gt; Name of database
           -database_letters  =&gt; Number of residues in database
           -database_entries  =&gt; Number of entries in database
           -hits              =&gt; array ref of Bio::Search::Hit::HitI objects
           -parameters        =&gt; hash ref of search parameters (key =&gt; value)
           -statistics        =&gt; hash ref of search statistics (key =&gt; value)
           -algorithm         =&gt; program name (blastx)
           -algorithm_version   =&gt; version of the algorithm (2.1.2)
           -algorithm_reference =&gt; literature reference string for this algorithm
           -rid               =&gt; value of the BLAST Request ID (eg. RID: ZABJ4EA7014)
           -hit_factory       =&gt; Bio::Factory::ObjectFactoryI capable of making
                                 Bio::Search::Hit::HitI objects
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $r_type = $hsp-&gt;algorithm
 Function: Obtain the name of the algorithm used to obtain the Result
 Returns : string (e.g., BLASTP)
 Args    : [optional] scalar string to set value
</pre> <h3>algorithm_version</h3>
<pre> Title   : algorithm_version
 Usage   : my $r_version = $hsp-&gt;algorithm_version
 Function: Obtain the version of the algorithm used to obtain the Result
 Returns : string (e.g., 2.1.2)
 Args    : [optional] scalar string to set algorithm version value
</pre> <h3>Bio::Search::Result::ResultI interface methods</h3>
<p>Bio::Search::Result::ResultI implementation</p> <h3>next_hit</h3>
<pre> Title   : next_hit
 Usage   : while( $hit = $result-&gt;next_hit()) { ... }
 Function: Returns the next available Hit object, representing potential
           matches between the query and various entities from the database.
 Returns : a Bio::Search::Hit::HitI object or undef if there are no more.
 Args    : none
</pre> <h3>query_name</h3>
<pre> Title   : query_name
 Usage   : $id = $result-&gt;query_name();
 Function: Get the string identifier of the query used by the
           algorithm that performed the search.
 Returns : a string.
 Args    : [optional] new string value for query name
</pre> <h3>query_accession</h3>
<pre> Title   : query_accession
 Usage   : $id = $result-&gt;query_accession();
 Function: Get the accession (if available) for the query sequence
 Returns : a string
 Args    : [optional] new string value for accession
</pre> <h3>query_gi</h3>
<pre> Title   : query_gi
 Usage   : $acc = $hit-&gt;query_gi();
 Function: Retrieve the NCBI Unique ID (aka the GI #),
           if available, for the query
 Returns : a scalar string (empty string if not set)
 Args    : none
</pre> <h3>query_length</h3>
<pre> Title   : query_length
 Usage   : $id = $result-&gt;query_length();
 Function: Get the length of the query sequence
           used in the search.
 Returns : a number
 Args    :  [optional] new integer value for query length
</pre> <h3>query_description</h3>
<pre> Title   : query_description
 Usage   : $id = $result-&gt;query_description();
 Function: Get the description of the query sequence
           used in the search.
 Returns : a string
 Args    : [optional] new string for the query description
</pre> <h3>database_name</h3>
<pre> Title   : database_name
 Usage   : $name = $result-&gt;database_name()
 Function: Used to obtain the name of the database that the query was searched
           against by the algorithm.
 Returns : a scalar string
 Args    : [optional] new string for the db name
</pre> <h3>database_letters</h3>
<pre> Title   : database_letters
 Usage   : $size = $result-&gt;database_letters()
 Function: Used to obtain the size of database that was searched against.
 Returns : a scalar integer (units specific to algorithm, but probably the
           total number of residues in the database, if available) or undef if
           the information was not available to the Processor object.
 Args    : [optional] new scalar integer for number of letters in db
</pre> <h3>database_entries</h3>
<pre> Title   : database_entries
 Usage   : $num_entries = $result-&gt;database_entries()
 Function: Used to obtain the number of entries contained in the database.
 Returns : a scalar integer representing the number of entities in the database
           or undef if the information was not available.
 Args    : [optional] new integer for the number of sequence entries in the db
</pre> <h3>get_parameter</h3>
<pre> Title   : get_parameter
 Usage   : my $gap_ext = $report-&gt;get_parameter('gapext')
 Function: Returns the value for a specific parameter used
           when running this report
 Returns : string
 Args    : name of parameter (string)
</pre> <h3>available_parameters</h3>
<pre> Title   : available_parameters
 Usage   : my @params = $report-&gt;available_paramters
 Function: Returns the names of the available parameters
 Returns : Return list of available parameters used for this report
 Args    : none
</pre> <h3>get_statistic</h3>
<pre> Title   : get_statistic
 Usage   : my $gap_ext = $report-&gt;get_statistic('kappa')
 Function: Returns the value for a specific statistic available 
           from this report
 Returns : string
 Args    : name of statistic (string)
</pre> <h3>available_statistics</h3>
<pre> Title   : available_statistics
 Usage   : my @statnames = $report-&gt;available_statistics
 Function: Returns the names of the available statistics
 Returns : Return list of available statistics used for this report
 Args    : none
</pre> <h3>Bio::Search::Report</h3>
<p>Bio::Search::Result::GenericResult specific methods</p> <h3>add_hit</h3>
<pre> Title   : add_hit
 Usage   : $report-&gt;add_hit($hit)
 Function: Adds a HitI to the stored list of hits
 Returns : Number of HitI currently stored
 Args    : Bio::Search::Hit::HitI
</pre> <h3>hit_factory</h3>
<pre> Title   : hit_factory
 Usage   : $hit-&gt;hit_factory($hit_factory)
 Function: Get/set the factory used to build HitI objects if necessary.
 Returns : Bio::Factory::ObjectFactoryI
 Args    : Bio::Factory::ObjectFactoryI
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Hit iterator to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
</pre> <h3>_nexthitindex</h3>
<pre> Title   : _nexthitindex
 Usage   : private
</pre> <h3>add_parameter</h3>
<pre> Title   : add_parameter
 Usage   : $report-&gt;add_parameter('gapext', 11);
 Function: Adds a parameter
 Returns : none
 Args    : key  - key value name for this parama
           value - value for this parameter
</pre> <h3>add_statistic</h3>
<pre> Title   : add_statistic
 Usage   : $report-&gt;add_statistic('lambda', 2.3);
 Function: Adds a parameter
 Returns : none
 Args    : key  - key value name for this parama
           value - value for this parameter
</pre> <h3>num_hits</h3>
<pre> Title   : num_hits
 Usage   : my $hitcount= $result-&gt;num_hits
 Function: returns the number of hits for this query result
 Returns : integer
 Args    : none
</pre> <h3>hits</h3>
<pre> Title   : hits
 Usage   : my @hits = $result-&gt;hits
 Function: Returns the available hits for this Result
 Returns : Array of L&lt;Bio::Search::Hit::HitI&gt; objects
 Args    : none
</pre> <h3>algorithm_reference</h3>
<pre> Title   : algorithm_reference
 Usage   : $obj-&gt;algorithm_reference($newval)
 Function: 
 Returns : string containing literature reference for the algorithm
 Args    : newvalue string (optional)
 Comments: Formerly named program_reference(), which is still supported
           for backwards compatibility.
</pre> <h3>program_reference</h3>
<pre> Title   : program_reference
 Usage   : $obj-&gt;program_reference()
 Function:
 Returns : string containing literature reference for the algorithm
 Args    : 
 Comments: Deprecated - use algorithm_reference() instead.
</pre> <h3>rid</h3>
<pre> Title   : rid
 Usage   : $obj-&gt;rid($newval)
 Function:
 Returns : value of the BLAST Request ID (eg. RID: ZABJ4EA7014)
 Args    : newvalue (optional)
 Comments: The default implementation in ResultI returns an empty string
           rather than throwing a NotImplemented exception, since
           the RID may not always be available and is not critical.
           See: (1) https://www.ncbi.nlm.nih.gov/Class/MLACourse/Modules/BLAST/rid.html
                (2) https://www.ncbi.nlm.nih.gov/staff/tao/URLAPI/new/node63.html
</pre> <h3>no_hits_found</h3>
<p>See documentation in <b>Bio::Search::Result::ResultI::no_hits_found()</b></p> <h3>set_no_hits_found</h3>
<p>See documentation in <b>Bio::Search::Result::ResultI::set_no_hits_found()</b></p> <h3>to_string</h3>
<pre> Title   : to_string
 Usage   : print $blast-&gt;to_string;
 Function: Returns a string representation for the Blast result. 
           Primarily intended for debugging purposes.
 Example : see usage
 Returns : A string of the form:
           [GenericResult] &lt;analysis_method&gt; query=&lt;name&gt; &lt;description&gt; db=&lt;database
           e.g.:
           [GenericResult] BLASTP query=YEL060C vacuolar protease B, db=PDBUNIQ 
 Args    : None
</pre>
