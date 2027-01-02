---
title: "Bio::DB::Query::GenBank(3)"
name: "bio-db-query-genbank"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-query-genbank/"
description: "Bio::DB::Query::GenBank – Build a GenBank Entrez Query"
---

<p>Bio::DB::Query::GenBank – Build a GenBank Entrez Query</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::DB::Query::GenBank;
   use Bio::DB::GenBank;
   my $query_string = 'Oryza[Organism] AND EST[Keyword]';
   my $query = Bio::DB::Query::GenBank-&gt;new(-db =&gt; 'nucleotide',
                                            -query =&gt; $query_string,
                                            -mindate =&gt; '2001',
                                            -maxdate =&gt; '2002');
   print $query-&gt;count,"\n";
   # get a Genbank database handle
   my $gb = Bio::DB::GenBank-&gt;new();
   my $stream = $gb-&gt;get_Stream_by_query($query);
   while (my $seq = $stream-&gt;next_seq) {
      # do something with the sequence object
   }
   # initialize the list yourself
   my $query = Bio::DB::Query::GenBank-&gt;new(-ids=&gt;[195052,2981014,11127914]);</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates NCBI Entrez queries. It can be used to store a list of GI numbers, to translate an Entrez query expression into a list of GI numbers, or to count the number of terms that would be returned by a query. Once created, the query object can be passed to a Bio::DB::GenBank object in order to retrieve the entries corresponding to the query.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email lstein@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $db = Bio::DB::Query::GenBank-&gt;new(@args)
 Function: create new query object
 Returns : new query object
 Args    : -db       database (see below for allowable values)
           -query    query string
           -mindate  minimum date to retrieve from (YYYY/MM/DD)
           -maxdate  maximum date to retrieve from (YYYY/MM/DD)
           -reldate  relative date to retrieve from (days)
           -datetype date field to use ('edat' or 'mdat')
           -ids      array ref of gids (overrides query)
           -maxids   the maximum number of IDs you wish to collect
                     (defaults to 100)
           -email    Email address; required if you want to decrease
                     delay time between queries
           -delay    Delay time (in seconds).  Note NCBI policy requires 4
                     seconds between requests unless an email is provided
</pre>
<p>This method creates a new query object. Typically you will specify a -db and a -query argument, possibly modified by -mindate, -maxdate, or -reldate. -mindate and -maxdate specify minimum and maximum dates for entries you are interested in retrieving, expressed in the form YYYY/MM/DD. -reldate is used to fetch entries that are more recent than the indicated number of days.</p>
<p>If you provide an array reference of IDs in -ids, the query will be ignored and the list of IDs will be used when the query is passed to a Bio::DB::GenBank object's <b>get_Stream_by_query()</b> method. A variety of IDs are automatically recognized, including GI numbers, Accession numbers, Accession.version numbers and locus names.</p>
<p>By default, the query will collect only the first 100 IDs and will generate an exception if you call the <b>ids()</b> method and the query returned more than that number. To increase this maximum, set -maxids to a number larger than the number of IDs you expect to obtain. This only affects the list of IDs you obtain when you call the <b>ids()</b> method, and does not affect in any way the number of entries you receive when you generate a SeqIO stream from the query.</p>
<p>-db option values:</p>

<pre>  The most commonly used databases are:
      protein
      nucleotide
      nuccore
      nucgss
      nucest
      unigene
  An up to date list of database names supported by NCBI eUtils is
  always available at:
  https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi?
  However, note that not all of these databases return datatypes that
  are parsable by Bio::DB::GenBank
</pre> <h3>cookie</h3>
<pre> Title   : cookie
 Usage   : ($cookie,$querynum) = $db-&gt;cookie
 Function: return the NCBI query cookie
 Returns : list of (cookie,querynum)
 Args    : none
</pre>
<p>NOTE: this information is used by Bio::DB::GenBank in conjunction with efetch.</p> <h3>_request_parameters</h3>
<pre> Title   : _request_parameters
 Usage   : ($method,$base,@params = $db-&gt;_request_parameters
 Function: return information needed to construct the request
 Returns : list of method, url base and key=&gt;value pairs
 Args    : none
</pre> <h3>count</h3>
<pre> Title   : count
 Usage   : $count = $db-&gt;count;
 Function: return count of number of entries retrieved by query
 Returns : integer
 Args    : none
</pre>
<p>Returns the number of entries that are matched by the query.</p> <h3>ids</h3>
<pre> Title   : ids
 Usage   : @ids = $db-&gt;ids([@ids])
 Function: get/set matching ids
 Returns : array of sequence ids
 Args    : (optional) array ref with new set of ids
</pre> <h3>query</h3>
<pre> Title   : query
 Usage   : $query = $db-&gt;query([$query])
 Function: get/set query string
 Returns : string
 Args    : (optional) new query string
</pre> <h3>_parse_response</h3>
<pre> Title   : _parse_response
 Usage   : $db-&gt;_parse_response($content)
 Function: parse out response
 Returns : empty
 Args    : none
 Throws  : 'unparseable output exception'
</pre> <h3>_generate_id_string</h3>
<pre> Title   : _generate_id_string
 Usage   : $string = $db-&gt;_generate_id_string
 Function: joins IDs together in string (possibly implementation-dependent)
 Returns : string of concatenated IDs
 Args    : array ref of ids (normally passed into the constructor)
</pre> <h3>delay_policy</h3>
<pre>  Title   : delay_policy
  Usage   : $secs = $self-&gt;delay_policy
  Function: NCBI requests a delay of 4 seconds between requests unless email is
            provided. This method implements a 4 second delay; use 'delay()' to
            override, though understand if no email is provided we are not
            responsible for users being IP-blocked by NCBI
  Returns : number of seconds to delay
  Args    : none
</pre>
