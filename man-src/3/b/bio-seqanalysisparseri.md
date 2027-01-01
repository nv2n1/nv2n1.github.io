---
title: "Bio::SeqAnalysisParserI(3)"
name: "bio-seqanalysisparseri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqanalysisparseri/"
description: "Bio::SeqAnalysisParserI – Sequence analysis output parser interface"
---

<p>Bio::SeqAnalysisParserI – Sequence analysis output parser interface</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a SeqAnalysisParserI somehow, e.g. by
    my $parser = Bio::Factory::SeqAnalysisParserFactory-&gt;get_parser(
                            '-input' =&gt; 'inputfile', '-method' =&gt; 'genscan');
    while( my $feature = $parser-&gt;next_feature() ) {
        print "Feature from ", $feature-&gt;start, " to ", $feature-&gt;end, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>SeqAnalysisParserI is a generic interface for describing sequence analysis result parsers. Sequence analysis in this sense is a search for similarities or the identification of features on the sequence, like a databank search or a a gene prediction result.</p>
<p>The concept behind this interface is to have a generic interface in sequence annotation pipelines (as used e.g. in high-throughput automated sequence annotation). This interface enables plug-and-play for new analysis methods and their corresponding parsers without the necessity for modifying the core of the annotation pipeline. In this concept the annotation pipeline has to rely on only a list of methods for which to process the results, and a factory from which it can obtain the corresponding parser implementing this interface.</p>
<p>See Bio::Factory::SeqAnalysisParserFactoryI and Bio::Factory::SeqAnalysisParserFactory for interface and an implementation of the corresponding factory.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp, Jason Stajich</h2>
<p>Email Hilmar Lapp &lt;hlapp@gmx.net&gt;, Jason Stajich &lt;jason@bioperl.org&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : $seqfeature = $obj-&gt;next_feature();
 Function: Returns the next feature available in the analysis result, or
           undef if there are no more features.
 Example :
 Returns : A Bio::SeqFeatureI implementing object, or undef if there are no
           more features.
 Args    : none
</pre>
