---
title: "Bio::Tools::Primer::AssessorI(3)"
name: "bio-tools-primer-assessori"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-primer-assessori/"
description: "Bio::Tools::Primer::AssessorI – interface for assessing primer pairs"
---

<p>Bio::Tools::Primer::AssessorI – interface for assessing primer pairs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::Primer::AssessorI;
    if( $obj-&gt;isa('Bio::Tools::Primer::AssessorI') ) {
        my $score = $obj-&gt;assess($primer_pair);
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Primer Assessor interface provides a interface for scoring functions of primer pairs to comply to. It is mainly used by Bio::Tools::Primer::Design module</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
