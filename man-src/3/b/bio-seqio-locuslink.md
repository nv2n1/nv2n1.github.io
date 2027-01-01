---
title: "Bio::SeqIO::locuslink(3)"
name: "bio-seqio-locuslink"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-locuslink/"
description: "Bio::SeqIO::locuslink – LocusLink input/output stream"
---

<p>Bio::SeqIO::locuslink – LocusLink input/output stream</p> <h2>SYNOPSIS</h2>
<pre><code>   # don't instantiate directly - instead do
   my $seqio = Bio::SeqIO-&gt;new(-format =&gt; "locuslink", -file =&gt; \STDIN);</code></pre><h2>DESCRIPTION</h2>
<p>This module parses LocusLink into Bio::SeqI objects with rich annotation, but no sequence.</p>
<p>The input file has to be in the LL_tmpl format - the tabular format will not work.</p>
<p>The way the current implementation populates the object is rather a draft work than a finished work of art. Note that at this stage the LocusLink entries cannot be round-tripped, because the parser loses certain information. For instance, most of the alternative transcript descriptions are not retained. The parser also misses any element that deals with visual representation (e.g., 'button') except for the URLs. Almost all of the pieces of the annotation are kept in a Bio::Annotation::Collection object, see Bio::Annotation::Collection for more information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Keith Ching</h2>
<p>Email kching at gnf.org</p> <h2>CONTRIBUTORS</h2>
<p>Hilmar Lapp, hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>
