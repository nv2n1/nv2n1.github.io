---
title: "Bio::Tools::EUtilities::Query::GlobalQuery(3)"
name: "bio-tools-eutilities-query-globalquery"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-eutilities-query-globalquery/"
description: "Bio::Tools::EUtilities::Query::GlobalQuery – Container class for egquery data."
---

<p>Bio::Tools::EUtilities::Query::GlobalQuery – Container class for egquery data.</p> <h2>VERSION</h2>
<p>version 1.77</p> <h2>SYNOPSIS</h2>
<pre><code>  #### should not create instance directly; Bio::Tools::EUtilities does this ####
  my $parser = Bio::Tools::EUtilities-&gt;new(-eutil =&gt; 'egquery',
                                           -term  =&gt; 'BRCA1');
  # $gquery is a Bio::Tools::EUtilities::Query::GlobalQuery
  while (my $gquery = $parser-&gt;next_GlobalQuery) {
     print $gquery-&gt;to_string."\n"; # stringify
     print "DB:".$gquery-&gt;get_db."\t".$gquery-&gt;get_count;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple container class for egquery data. Currently this just contains various accessors for the data, such as <b>get_database()</b>, <b>get_count()</b>, etc. for each item in a global query.</p> <h3>get_term</h3>
<pre> Title   : get_term
 Usage   : $st = $qd-&gt;get_term;
 Function: retrieve the term for the global search
 Returns : string
 Args    : none
</pre> <h3>get_database</h3>
<pre> Title   : get_database
 Usage   : $ct = $qd-&gt;get_database;
 Function: retrieve the database
 Returns : string
 Args    : none
</pre> <h3>get_count</h3>
<pre> Title   : get_count
 Usage   : $ct = $qd-&gt;get_count;
 Function: retrieve the count for the database
 Returns : string
 Args    : none
</pre> <h3>get_status</h3>
<pre> Title   : get_status
 Usage   : $st = $qd-&gt;get_status;
 Function: retrieve the query status for database in db()
 Returns : string
 Args    : none
</pre> <h3>get_menu_name</h3>
<pre> Title   : get_menu_name
 Usage   : $ct = $qd-&gt;get_menu_name;
 Function: retrieve the full name for the database in db()
 Returns : string
 Args    : None
</pre> <h3>to_string</h3>
<pre> Title    : to_string
 Usage    : $foo-&gt;to_string()
 Function : converts current object to string
 Returns  : none
 Args     : (optional) simple data for text formatting
 Note     : Used generally for debugging and for the print_GlobalQuery method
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
