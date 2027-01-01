---
title: "Bio::Search::GenericDatabase(3)"
name: "bio-search-genericdatabase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-genericdatabase/"
description: "Bio::Search::GenericDatabase – Generic implementation of Bio::Search::DatabaseI"
---

<p>Bio::Search::GenericDatabase – Generic implementation of Bio::Search::DatabaseI</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::GenericDatabase;
    $db = Bio::Search::GenericDatabase-&gt;new( -name =&gt; 'my Blast db',
                                             -date =&gt; '2001-03-13',
                                             -length =&gt; 2352511,
                                             -entries =&gt; 250000 );
    $name = $db-&gt;name();
    $date = $db-&gt;date();
    $num_letters = $db-&gt;letters();
    $num_entries = $db-&gt;entries();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a basic implementation of Bio::Search::DatabaseI. See documentation in that module for more information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Steve Chervitz &lt;sac@bioperl.org&gt;</p>
<p>See the FEEDBACK section for where to send bug reports and comments.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Steve Chervitz. All Rights Reserved.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods.</p> <h3>name</h3>
<p>See Bio::Search::DatabaseI::name() for documentation</p>
<p>This implementation is a combined set/get accessor.</p> <h3>date</h3>
<p>See Bio::Search::DatabaseI::date() for documentation</p>
<p>This implementation is a combined set/get accessor.</p> <h3>letters</h3>
<p>See Bio::Search::DatabaseI::letters() for documentation</p>
<p>This implementation is a combined set/get accessor.</p> <h3>entries</h3>
<p>See Bio::Search::DatabaseI::entries() for documentation</p>
<p>This implementation is a combined set/get accessor.</p>
