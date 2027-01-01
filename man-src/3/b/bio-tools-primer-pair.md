---
title: "Bio::Tools::Primer::Pair(3)"
name: "bio-tools-primer-pair"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-primer-pair/"
description: "Bio::Tools::Primer::Pair – two primers on left and right side"
---

<p>Bio::Tools::Primer::Pair – two primers on left and right side</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::Primer::Pair;
    my $pair = Bio::Tools::Primer::Pair-&gt;new( -left =&gt; $leftp , -right =&gt; $rightp);
    # helper functions
    print "GC percentage different",$pf-&gt;gc_difference(),"\n";
    print "product length is ",$pf-&gt;product_length,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>Primer Pairs represents one primer in a primer pair. This object is mainly for designing primers, and probably principly used in the primer design system</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney-at-ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>
