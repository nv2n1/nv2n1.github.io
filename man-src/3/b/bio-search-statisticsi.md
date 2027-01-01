---
title: "Bio::Search::StatisticsI(3)"
name: "bio-search-statisticsi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-statisticsi/"
description: "Bio::Search::StatisticsI – A Base object for statistics"
---

<p>Bio::Search::StatisticsI – A Base object for statistics</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this object directly, it provides the following methods
  # for its subclasses
  my $void   = $obj-&gt;set_statistic("statistic_name","statistic_value"); 
  my $value  = $obj-&gt;get_statistic("statistic_name");</code></pre><h2>DESCRIPTION</h2>
<p>This is a basic container to hold the statistics returned from a program.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chad Matsalla</h2>
<p>Email bioinformatics1 at dieselwurks dot com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_statistic</h3>
<pre> Title   : get_statistic
 Usage   : $statistic_object-&gt;get_statistic($statistic_name);
 Function: Get the value of a statistic named $statistic_name
 Returns : A scalar that should be a string
 Args    : A scalar that should be a string
</pre> <h3>set_statistic</h3>
<pre> Title   : set_statistic
 Usage   : $statistic_object-&gt;set_statistic($statistic_name =&gt; $statistic_value);
 Function: Set the value of a statistic named $statistic_name to $statistic_value
 Returns : Void
 Args    : A hash containing name=&gt;value pairs
</pre>
