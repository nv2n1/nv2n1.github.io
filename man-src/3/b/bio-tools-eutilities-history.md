---
title: "Bio::Tools::EUtilities::History(3)"
name: "bio-tools-eutilities-history"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-history/"
description: "Bio::Tools::EUtilities::History – Lightweight implementation of HistoryI interface (not bound to filehandles, extraneous methods, etc)."
---

<p>Bio::Tools::EUtilities::History – Lightweight implementation of HistoryI interface (not bound to filehandles, extraneous methods, etc).</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  #should work for any class which is-a HistoryI
  if ($obj-&gt;has_History) {
      # do something here
  }
  ($webenv, $querykey) = $obj-&gt;history;
  $obj-&gt;history($webenv, $querykey);
  $webenv = $obj-&gt;get_webenv;
  $query_key = $obj-&gt;get_query_key;</code></pre><h2>DESCRIPTION</h2>
<p>This class extends methods for any EUtilDataI implementation allow instances to dealwith NCBI history data (WebEnv and query_key). These can be used as parameters for further queries against data sets stored on the NCBI server, much like NCBI's Entrez search history. These are important when one wants to run complex queries using esearch, retrieve related data using elink, and retrieve large datasets using epost/efetch.</p>
<p>This class is the simplest implementation and merely holds data for future queries from any HistoryI. See also Bio::Tools::EUtilities::Query (esearch) and Bio::Tools::EUtilities::LinkSet (elink), which also implement HistoryI.</p> <h3>history</h3>
<pre> Title    : history
 Usage    : my ($webenv, $qk) = $hist-&gt;history
 Function : Get/Set two-element list of webenv() and query_key()
 Returns  : array
 Args     : two-element list of webenv, query key
</pre> <h3>get_webenv</h3>
<pre> Title    : get_webenv
 Usage    : my $webenv = $hist-&gt;get_webenv
 Function : returns web environment key needed to retrieve results from
            NCBI server
 Returns  : string (encoded key)
 Args     : none
</pre> <h3>get_query_key</h3>
<pre> Title    : get_query_key
 Usage    : my $qk = $hist-&gt;get_query_key
 Function : returns query key (integer) for the history number for this session
 Returns  : integer
 Args     : none
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting
 Note     : Used generally for debugging and for the print_* methods
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org               - General discussion
  https://bioperl.org/Support.html    - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i> rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bio-eutilities/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Fields &lt;cjfields@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2006-2013 by Chris Fields.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
