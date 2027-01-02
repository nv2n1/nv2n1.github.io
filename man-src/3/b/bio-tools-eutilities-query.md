---
title: "Bio::Tools::EUtilities::Query(3)"
name: "bio-tools-eutilities-query"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-query/"
description: "Bio::Tools::EUtilities::Query – Parse and collect esearch, epost, espell, egquery information."
---

<p>Bio::Tools::EUtilities::Query – Parse and collect esearch, epost, espell, egquery information.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  ### should not create instance directly; Bio::Tools::EUtilities does this ###
  # can also use '-response' (for HTTP::Response objects) or '-fh' (for
  # filehandles)
  my $info = Bio::Tools::EUtilities-&gt;new(-eutil =&gt; 'esearch',
                                         -file =&gt; 'esearch.xml');
  # esearch
  # esearch with history
  # egquery
  # espell (just for completeness, really)</code></pre><h2>DESCRIPTION</h2>
<p>Pluggable module for handling query-related data returned from eutils.</p> <h2>Bio::Tools::EUtilities::Query methods</h2> <h3>to_string</h3>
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
