---
title: "Bio::Search::Result::HMMERResult(3)"
name: "bio-search-result-hmmerresult"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-hmmerresult/"
description: "Bio::Search::Result::HMMERResult – A Result object for HMMER results"
---

<p>Bio::Search::Result::HMMERResult – A Result object for HMMER results</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::Result::HMMERResult;
    my $result = Bio::Search::Result::HMMERResult-&gt;new
    ( -hmm_name =&gt; 'pfam',
      -sequence_file =&gt; 'roa1.pep',
      -hits =&gt; \@hits);
    # generally we use Bio::SearchIO to build these objects
    use Bio::SearchIO;
    my $in = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer',
                               -file   =&gt; 'result.hmmer');
    while( my $result = $in-&gt;next_result ) {
        print $result-&gt;query_name, " ", $result-&gt;algorithm, " ", $result-&gt;num_hits(), " hits\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a specialization of Bio::Search::Result::GenericResult. There are a few extra methods, specifically sequence_file, hmm_name, next_models, and models.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Result::HMMERResult-&gt;new();
 Function: Builds a new Bio::Search::Result::HMMERResult object
 Returns : Bio::Search::Result::HMMERResult
 Args    : -hmm_name =&gt; string, name of hmm file
           -sequence_file =&gt; name of the sequence file
</pre>
<p>plus Bio::Search::Result::GenericResult parameters</p>

<pre>           -query_name        =&gt; Name of query Sequence
           -query_accession   =&gt; Query accession number (if available)
           -query_description =&gt; Description of query sequence
           -query_length      =&gt; Length of query sequence
           -database_name     =&gt; Name of database
           -database_letters  =&gt; Number of residues in database
           -database_entries  =&gt; Number of entries in database
           -parameters        =&gt; hash ref of search parameters (key =&gt; value)
           -statistics        =&gt; hash ref of search statistics (key =&gt; value)
           -algorithm         =&gt; program name (blastx)
           -algorithm_version =&gt; version of the algorithm (2.1.2)
           -program_reference =&gt; literature reference string for this algorithm
</pre> <h3>hmm_name</h3>
<pre> Title   : hmm_name
 Usage   : $obj-&gt;hmm_name($newval)
 Function: Get/Set the value of hmm_name
 Returns : value of hmm_name
 Args    : newvalue (optional)
</pre> <h3>sequence_file</h3>
<pre> Title   : sequence_file
 Usage   : $obj-&gt;sequence_file($newval)
 Function: Get/Set the value of sequence_file
 Returns : value of sequence_file
 Args    : newvalue (optional)
</pre> <h3>next_model</h3>
<pre> Title   : next_model
 Usage   : my $domain = $result-&gt;next_model
 Function: Returns the next domain - this
           is an alias for next_hit
 Returns : L&lt;Bio::Search::Hit::HitI&gt; object
 Args    : none
</pre> <h3>models</h3>
<pre> Title   : models
 Usage   : my @domains = $result-&gt;models;
 Function: Returns the list of HMM models seen - this
           is an alias for hits()
 Returns : Array of L&lt;Bio::Search::Hit::HitI&gt; objects
 Args    : none
</pre> <h3>Bio::Search::Result::GenericResult inherited methods</h3> <h3>algorithm</h3>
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
</pre> <h3>Bio::Search::Result::GenericResult specific methods</h3> <h3>add_hit</h3>
<pre> Title   : add_hit
 Usage   : $report-&gt;add_hit($hit)
 Function: Adds a HitI to the stored list of hits
 Returns : Number of HitI currently stored
 Args    : Bio::Search::Hit::HitI
</pre> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $result-&gt;rewind;
 Function: Allow one to reset the Hit iteration to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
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
</pre> <h3>program_reference</h3>
<pre> Title   : program_reference
 Usage   : $obj-&gt;program_reference($newval)
 Function:
 Returns : value of the literature reference for the algorithm
 Args    : newvalue (optional)
</pre>
