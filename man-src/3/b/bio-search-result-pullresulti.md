---
title: "Bio::Search::Result::PullResultI(3)"
name: "bio-search-result-pullresulti"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-pullresulti/"
description: "Bio::Search::Result::PullResultI – Bio::Search::Result::ResultI interface for 'pull' parsers"
---

<p>Bio::Search::Result::PullResultI – Bio::Search::Result::ResultI interface for <br/> 'pull' parsers</p> <h2>SYNOPSIS</h2>
<pre><code>    # This is an interface and cannot be instantiated
    # typically one gets Results from a SearchIO stream
    use Bio::SearchIO;
    my $io = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer_pull',
                                -file   =&gt; 't/data/hmmpfam.out');
    my $result = $io-&gt;next_result;
    while( $hit = $result-&gt;next_hit()) {
        # enter code here for hit processing
    }
    my $id = $result-&gt;query_name();
    my $desc = $result-&gt;query_description();
    my $dbname = $result-&gt;database_name();
    my $size = $result-&gt;database_letters();
    my $num_entries = $result-&gt;database_entries();
    my $gap_ext = $result-&gt;get_parameter('gapext');
    my @params = $result-&gt;available_parameters;
    my $kappa = $result-&gt;get_statistic('kappa');
    my @statnames = $result-&gt;available_statistics;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Search::Result::ResultI objects are data structures containing the results from the execution of a search algorithm. As such, it may contain various algorithm specific information as well as details of the execution, but will contain a few fundamental elements, including the ability to return Bio::Search::Hit::HitI objects.</p>
<p>PullResultI is for fast implementations that only do parsing work on the result data when you actually request information by calling one of the ResultI methods.</p>
<p>Many methods of ResultI are implemented in a way suitable for inheriting classes that use Bio::PullParserI. It only really makes sense for PullResult modules to be created by (and have as a -parent) SearchIO modules written using PullParserI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 Sendu Bala.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_setup</h3>
<pre> Title   : _setup
 Usage   : $self-&gt;_setup(@args)
 Function: Implementers should call this to setup common fields and deal with
           common arguments to new().
 Returns : n/a
 Args    : @args received in new().
</pre> <h3>next_hit</h3>
<pre> Title   : next_hit
 Usage   : while( $hit = $result-&gt;next_hit()) { ... }
 Function: Returns the next available Hit object, representing potential
           matches between the query and various entities from the database.
 Returns : a Bio::Search::Hit::HitI object or undef if there are no more.
 Args    : none
</pre> <h3>sort_hits</h3>
<pre> Title          : sort_hits
 Usage          : $result-&gt;sort_hits(\&amp;sort_function)
 Function       : Sorts the available hit objects by a user-supplied function.
              Defaults to sort by descending score.
 Returns        : n/a
 Args           : A coderef for the sort function. See the documentation on the Perl
              sort() function for guidelines on writing sort functions.  
 Note           : To access the special variables $a and $b used by the Perl sort()
              function the user function must access Bio::Search::Result::ResultI namespace. 
              For example, use : 
              $result-&gt;sort_hits(sub{$Bio::Search::Result::ResultI::a-&gt;length &lt;=&gt; 
                                                         $Bio::Search::Result::ResultI::b-&gt;length});
              NOT $result-&gt;sort_hits($a-&gt;length &lt;=&gt;$b-&gt;length);
</pre> <h3>query_name</h3>
<pre> Title   : query_name
 Usage   : $id = $result-&gt;query_name();
 Function: Get the string identifier of the query used by the
           algorithm that performed the search.
 Returns : a string.
 Args    : none
</pre> <h3>query_accession</h3>
<pre> Title   : query_accession
 Usage   : $id = $result-&gt;query_accession();
 Function: Get the accession (if available) for the query sequence
 Returns : a string
 Args    : none
</pre> <h3>query_length</h3>
<pre> Title   : query_length
 Usage   : $id = $result-&gt;query_length();
 Function: Get the length of the query sequence used in the search.
 Returns : a number
 Args    : none
</pre> <h3>query_description</h3>
<pre> Title   : query_description
 Usage   : $id = $result-&gt;query_description();
 Function: Get the description of the query sequence
           used in the search.
 Returns : a string
 Args    : none
</pre> <h3>database_name</h3>
<pre> Title   : database_name
 Usage   : $name = $result-&gt;database_name()
 Function: Used to obtain the name of the database that the query was searched
           against by the algorithm.
 Returns : a scalar string
 Args    : none
</pre> <h3>database_letters</h3>
<pre> Title   : database_letters
 Usage   : $size = $result-&gt;database_letters()
 Function: Used to obtain the size of database that was searched against.
 Returns : a scalar integer (units specific to algorithm, but probably the
           total number of residues in the database, if available) or undef if
           the information was not available to the Processor object.
 Args    : none
</pre> <h3>database_entries</h3>
<pre> Title   : database_entries
 Usage   : $num_entries = $result-&gt;database_entries()
 Function: Used to obtain the number of entries contained in the database.
 Returns : a scalar integer representing the number of entities in the database
           or undef if the information was not available.
 Args    : none
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $r_type = $result-&gt;algorithm
 Function: Obtain the name of the algorithm used to obtain the Result
 Returns : string (e.g., BLASTP)
 Args    : [optional] scalar string to set value
</pre> <h3>algorithm_version</h3>
<pre> Title   : algorithm_version
 Usage   : my $r_version = $result-&gt;algorithm_version
 Function: Obtain the version of the algorithm used to obtain the Result
 Returns : string (e.g., 2.1.2)
 Args    : [optional] scalar string to set algorithm version value
</pre> <h3>algorithm_reference</h3>
<pre> Title   : algorithm_reference
 Usage   : $obj-&gt;algorithm_reference($newval)
 Function: 
 Returns : value of the literature reference for the algorithm
 Args    : newvalue (optional)
 Comments: The default implementation in ResultI returns an empty string
           rather than throwing a NotImplemented exception, since
           the ref may not always be available and is not critical.
</pre> <h3>num_hits</h3>
<pre> Title   : num_hits
 Usage   : my $hitcount= $result-&gt;num_hits
 Function: returns the number of hits for this query result
 Returns : integer
 Args    : none
</pre> <h3>hits</h3>
<pre> Title   : hits
 Usage   : my @hits = $result-&gt;hits
 Function: Returns the HitI objects contained within this Result
 Returns : Array of Bio::Search::Hit::HitI objects
 Args    : none
</pre>
<p>See Also: Bio::Search::Hit::HitI</p> <h3>no_hits_found</h3>
<pre> Usage     : $nohits = $blast-&gt;no_hits_found();
 Function  : Get boolean indicator indicating whether or not any hits
             were present in the report.
             This is NOT the same as determining the number of hits via
             the hits() method, which will return zero hits if there were no
             hits in the report or if all hits were filtered out during the
             parse.
             Thus, this method can be used to distinguish these possibilities
             for hitless reports generated when filtering.
 Returns   : Boolean
 Args      : none
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Hit iterator to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
</pre> <h3>get_parameter</h3>
<pre> Title   : get_parameter
 Usage   : my $gap_ext = $result-&gt;get_parameter('gapext')
 Function: Returns the value for a specific parameter used
           when running this result
 Returns : string
 Args    : name of parameter (string)
</pre> <h3>available_parameters</h3>
<pre> Title   : available_parameters
 Usage   : my @params = $result-&gt;available_parameters
 Function: Returns the names of the available parameters
 Returns : Return list of available parameters used for this result
 Args    : none
</pre> <h3>add_parameter</h3>
<pre> Title   : add_parameter
 Usage   : $result-&gt;add_parameter('gapext', 11);
 Function: Adds a parameter
 Returns : none
 Args    : key  - key value name for this parama
           value - value for this parameter
</pre> <h3>get_statistic</h3>
<pre> Title   : get_statistic
 Usage   : my $gap_ext = $result-&gt;get_statistic('kappa')
 Function: Returns the value for a specific statistic available 
           from this result
 Returns : string
 Args    : name of statistic (string)
</pre> <h3>available_statistics</h3>
<pre> Title   : available_statistics
 Usage   : my @statnames = $result-&gt;available_statistics
 Function: Returns the names of the available statistics
 Returns : Return list of available statistics used for this result
 Args    : none
</pre> <h3>add_statistic</h3>
<pre> Title   : add_statistic
 Usage   : $result-&gt;add_statistic('lambda', 2.3);
 Function: Adds a statistic
 Returns : none
 Args    : key  - key value name for this statistic
           value - value for this statistic
</pre>
