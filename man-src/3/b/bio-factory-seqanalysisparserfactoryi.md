---
title: "Bio::Factory::SeqAnalysisParserFactoryI(3)"
name: "bio-factory-seqanalysisparserfactoryi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-seqanalysisparserfactoryi/"
description: "Bio::Factory::SeqAnalysisParserFactoryI – interface describing objects capable of creating SeqAnalysisParserI compliant parsers"
---

<p>Bio::Factory::SeqAnalysisParserFactoryI – interface describing objects capable <br/> of creating SeqAnalysisParserI compliant parsers</p> <h2>SYNOPSIS</h2>
<pre><code>    # initialize an object implementing this interface, e.g.
    $factory = Bio::Factory::SeqAnalysisParserFactory-&gt;new();
    # obtain a parser object
    $parser = $factory-&gt;get_parser(-input=&gt;$inputobj,
                                   -params=&gt;[@params],
                                   -method =&gt; $method);
    # $parser is an object implementing Bio::SeqAnalysisParserI
    # annotate sequence with features produced by parser
    while(my $feat = $parser-&gt;next_feature()) {
        $seq-&gt;add_SeqFeature($feat);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is an interface for factory classes capable of instantiating SeqAnalysisParserI implementing parsers.</p>
<p>The concept behind the interface is a generic analysis result parsing in high-throughput automated sequence annotation pipelines. See Bio::SeqAnalysisParserI for more documentation of this concept.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_parser</h3>
<pre> Title   : get_parser
 Usage   : $factory-&gt;get_parser(-input=&gt;$inputobj, 
                                [ -params=&gt;[@params] ],
                                -method =&gt; $method)
 Function: Creates and returns a parser object for the given input and method.
           The type of input which is suitable depends on the implementation,
           but a good-style implementation should allow both file names and
           streams (filehandles).
           A particular implementation may not be able to create a parser for
           the requested method. In this case it shall return undef.
           Parameters (-params argument) are passed on to the parser object
           and therefore are specific to the parser to be created. An
           implementation of this interface should make this argument optional.
 Example :
 Returns : A Bio::SeqAnalysisParserI implementing object.
 Args    : B&lt;input&gt;  - object/file where analysis results are coming from,
           B&lt;params&gt; - parameter to use when parsing/running analysis
           B&lt;method&gt; - method of analysis
</pre>
