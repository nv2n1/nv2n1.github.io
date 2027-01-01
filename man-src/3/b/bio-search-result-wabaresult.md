---
title: "Bio::Search::Result::WABAResult(3)"
name: "bio-search-result-wabaresult"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-result-wabaresult/"
description: "Bio::Search::Result::WABAResult – Result object for WABA alignment output"
---

<p>Bio::Search::Result::WABAResult – Result object for WABA alignment output</p> <h2>SYNOPSIS</h2>
<pre><code># use this object exactly as you would a GenericResult # the only extra method is query_database which is the # name of the file where the query sequence came from</code></pre><h2>DESCRIPTION</h2>
<p>This object is for WABA result output, there is little difference between this object and a GenericResult save the addition of one method query_database. Expect many of the fields for GenericResult to be empty however as WABA was not intended to provide a lot of extra information other than the alignment.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Search::Result::WABAResult-&gt;new();
 Function: Builds a new Bio::Search::Result::WABAResult object 
 Returns : Bio::Search::Result::WABAResult
 Args    : -query_database =&gt; &quot;name of the database where the query came from&quot;
</pre> <h3>query_database</h3>
<pre> Title   : query_database
 Usage   : $obj-&gt;query_database($newval)
 Function: Data field for the database filename where the 
           query sequence came from
 Returns : value of query_database
 Args    : newvalue (optional)
</pre> <h3>All other methods are inherited from Bio::Search::Result::GenericResult</h3>
<p>See the Bio::Search::Result::GenericResult for complete documentation of the rest of the methods that are available for this module.</p>
