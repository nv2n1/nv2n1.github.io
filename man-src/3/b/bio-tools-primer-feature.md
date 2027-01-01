---
title: "Bio::Tools::Primer::Feature(3)"
name: "bio-tools-primer-feature"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-primer-feature/"
description: "Bio::Tools::Primer::Feature – position of a single primer"
---

<p>Bio::Tools::Primer::Feature – position of a single primer</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::Primer::Feature;
    my $pf = Bio::Tools::Primer::Feature-&gt;new( -start =&gt; $start, -end =&gt; $end, -strand =&gt; $strand);
    $pf-&gt;attach_seq($seq);
    # is a SeqFeatureI
    print "primer starts at ",$pf-&gt;start," with sequence ",$pf-&gt;seq-&gt;seq(),"\n";
    # helper functions
    print "GC percentage ",$pf-&gt;gc(),"\n";
    print "has inversion of size 4 at ",$pf-&gt;inversion(4),"\n";</code></pre><h2>DESCRIPTION</h2>
<p>Primer Features represents one primer in a primer pair. This object is mainly for designing primers, and probably principly used in the primer design system</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
