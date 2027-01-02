---
title: "Bio::Tools::EUtilities::Summary(3)"
name: "bio-tools-eutilities-summary"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-summary/"
description: "Bio::Tools::EUtilities::Summary – Class for handling data output (XML) from esummary."
---

<p>Bio::Tools::EUtilities::Summary – Class for handling data output (XML) from esummary.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  #### should not create instance directly; Bio::Tools::EUtilities does this ####
  my $esum = Bio::Tools::EUtilities-&gt;new(-eutil =&gt; 'esummary',
                                         -file =&gt; 'summary.xml');
  # can also use '-response' (for HTTP::Response objects) or '-fh' (for filehandles)
  while (my $docsum = $esum-&gt;next_DocSum) {
      my $id = $docsum-&gt;get_ids;  # EUtilDataI compliant method, returns docsum ID
      my @names = $docsum-&gt;get_item_names;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class handles data output (XML) from esummary.</p>
<p>esummary retrieves information in the form of document summaries (docsums) when passed a list of primary IDs or if using a previous search history.</p>
<p>This module breaks down the returned data from esummary into individual document summaries per ID (using a DocSum object). As the data in a docsum can be nested, subclasses of DocSums (Item, ListItem, Structure) are also present.</p>
<p>Further documentation for Link and Field subclass methods is included below.</p> <h3>to_string</h3>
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
