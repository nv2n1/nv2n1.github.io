---
title: "Bio::AnalysisParserI(3)"
name: "bio-analysisparseri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-analysisparseri/"
description: "Bio::AnalysisParserI – Generic analysis output parser interface"
---

<p>Bio::AnalysisParserI – Generic analysis output parser interface</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a AnalysisParserI somehow.
    # Eventually, there may be an Bio::Factory::AnalysisParserFactory.
    # For now a SearchIO object, an implementation of AnalysisParserI, can be created 
    # directly, as in the following:
    my $parser = Bio::SearchIO-&gt;new(
                                    '-file'   =&gt; 'inputfile',
                                    '-format' =&gt; 'blast'); 
    while( my $result = $parser-&gt;next_result() ) {
        print "Result:  ", $result-&gt;analysis_method, 
              ", Query:  ", $result-&gt;query_name, "\n";
          while( my $feature = $result-&gt;next_feature() ) {
              print "Feature from ", $feature-&gt;start, " to ", 
                    $feature-&gt;end, "\n";
          }
    }</code></pre><h2>DESCRIPTION</h2>
<p>AnalysisParserI is a interface for describing generic analysis result parsers. This module makes no assumption about the nature of analysis being parsed, only that zero or more result sets can be obtained from the input source.</p>
<p>This module was derived from Bio::SeqAnalysisParserI, the differences being</p>
<dl> 
<dt>1. <b>next_feature()</b> was replaced with <b>next_result()</b>.</dt> 
<dd>Instead of flattening a stream containing potentially multiple analysis results into a single set of features, AnalysisParserI segments the stream in terms of analysis result sets (Bio::AnalysisResultI objects). Each AnalysisResultI can then be queried for its features (if any) as well as other information about the result</dd> 
<dt>2. AnalysisParserI is a pure interface.</dt> 
<dd>It does not inherit from Bio::Root::RootI and does not provide a <b>new()</b> method. Implementations are free to choose how to implement it.</dd>
</dl> <h3>Rationale (copied from Bio::SeqAnalysisParserI)</h3>
<p>The concept behind this interface is to have a generic interface in sequence annotation pipelines (as used e.g. in high-throughput automated sequence annotation). This interface enables plug-and-play for new analysis methods and their corresponding parsers without the necessity for modifying the core of the annotation pipeline. In this concept the annotation pipeline has to rely on only a list of methods for which to process the results, and a factory from which it can obtain the corresponding parser implementing this interface.</p> <h3>TODO</h3>
<p>Create Bio::Factory::AnalysisParserFactoryI and Bio::Factory::AnalysisParserFactory for interface and an implementation. Note that this factory could return Bio::SearchIO-derived objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Steve Chervitz, Jason Stajich, Hilmar Lapp</h2>
<p>Email sac@bioperl.org</p>
<p>Authors of Bio::SeqAnalysisParserI on which this module is based: Email jason@bioperl.org Email hlapp@gmx.net</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Steve Chervitz. All Rights Reserved.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : $result = $obj-&gt;next_result();
 Function: Returns the next result available from the input, or
           undef if there are no more results.
 Example :
 Returns : A Bio::Search::Result::ResultI implementing object, 
           or undef if there are no more results.
 Args    : none
</pre>
