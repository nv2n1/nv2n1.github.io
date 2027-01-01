---
title: "Bio::DB::QueryI(3)"
name: "bio-db-queryi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-queryi/"
description: "Bio::DB::QueryI – Object Interface to queryable sequence databases"
---

<p>Bio::DB::QueryI – Object Interface to queryable sequence databases</p> <h2>SYNOPSIS</h2>
<pre><code>   # using Bio::DB::Query::GenBank as an example
   my $query_string = 'Oryza[Organism] AND EST[Keyword]';
   my $query = Bio::DB::Query::GenBank-&gt;new(-db=&gt;'nucleotide',
                                            -query=&gt;$query_string);
   my $count = $query-&gt;count;
   my @ids   = $query-&gt;ids;
   # get a genbank database handle
   $gb = Bio::DB::GenBank-&gt;new();
   my $stream = $db-&gt;get_Stream_by_query($query);
   while (my $seq = $stream-&gt;next_seq) {
      ...
   }
   # initialize the list yourself
   my $query = Bio::DB::Query::GenBank-&gt;new(-ids=&gt;['X1012','CA12345']);</code></pre><h2>DESCRIPTION</h2>
<p>This interface provides facilities for managing sequence queries such as those offered by Entrez. A query object is created by calling <b>new()</b> with a database-specific argument list. From the query object you can either obtain the list of IDs returned by the query, or a count of entries that would be returned. You can pass the query object to a Bio::DB::RandomAccessI object to return the entries themselves as a list or a stream.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : $db = Bio::DB::QueryI-&gt;new(@args);
 Function: constructor
 Returns : QueryI object
 Args    : -query       a query string
           -ids         a list of ids as an arrayref
</pre>
<p>Create new QueryI object. You may initialize with either a query string or with a list of ids. If both ids and a query are provided, the former takes precedence.</p>
<p>Subclasses may recognize additional arguments.</p> <h3>count</h3>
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
</pre>
