---
title: "Bio::Factory::SeqAnalysisParserFactory(3)"
name: "bio-factory-seqanalysisparserfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-seqanalysisparserfactory/"
description: "Bio::Factory::SeqAnalysisParserFactory – class capable of creating SeqAnalysisParserI compliant parsers"
---

<p>Bio::Factory::SeqAnalysisParserFactory – class capable of creating SeqAnalysisParserI compliant parsers</p> <h2>SYNOPSIS</h2>
<pre><code>    # initialize an object implementing this interface, e.g.
    $factory = Bio::Factory::SeqAnalysisParserFactory-&gt;new();
    # find out the methods it knows about
    print "registered methods: ",
          join(', ', keys %{$factory-&gt;driver_table}), "\n";
    # obtain a parser object
    $parser = $factory-&gt;get_parser(-input=&gt;$inputobj,
                                   -params=&gt;[@params],
                                   -method =&gt; $method);
    # $parser is an object implementing Bio::SeqAnalysisParserI
    # annotate sequence with features produced by parser
    while(my $feat = $parser-&gt;next_feature()) {
        $seq-&gt;add_SeqFeature($feat);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a factory class capable of instantiating SeqAnalysisParserI implementing parsers.</p>
<p>The concept behind this class and the interface it implements (Bio::Factory::SeqAnalysisParserFactoryI) is a generic analysis result parsing in high-throughput automated sequence annotation pipelines. See Bio::SeqAnalysisParserI for more documentation of this concept.</p>
<p>You can always find out the methods an instance of this class knows about by the way given in the SYNOPSIS section. By default, and assuming that the documentation is up-to-date, this will comprise of genscan, mzef, estscan, blast, hmmer, gff, and sim4 (all case-insensitive).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
           Both file names and streams (filehandles) are allowed.
           Parameters (-params argument) are passed on to the parser object
           and therefore are specific to the parser to be created.
 Example :
 Returns : A Bio::SeqAnalysisParserI implementing object. Exception if
           creation of the parser object fails.
 Args    : B&lt;input&gt;  - object/file where analysis results are coming from,
           B&lt;params&gt; - parameter to use when parsing/running analysis
           B&lt;method&gt; - method of analysis
</pre> <h3>register_driver</h3>
<pre> Title   : register_driver
 Usage   : $factory-&gt;register_driver(&quot;genscan&quot;, &quot;Bio::Tools::Genscan&quot;);
 Function: Registers a driver a factory class should be able to instantiate.
           This method can be called both as an instance and as a
           class method.
 Returns : 
 Args    : Key of the driver (string) and the module implementing the driver
           (string).
</pre> <h3>driver_table</h3>
<pre> Title   : driver_table
 Usage   : $table = $factory-&gt;driver_table();
 Function: Returns a reference to the hash table storing associations of
           methods with drivers.
           You use this table to look up registered methods (keys) and
           drivers (values).
           In this implementation the table is class-specific and
           therefore shared by all instances. You can override this in
           a derived class, but note that this method can be called
           both as an instance and a class method.
           This will be the table used by the object internally. You
           should definitely know what you're doing if you modify the
           table's contents.  Modifications are shared by _all_
           instances, those present and those yet to be created.
 Returns : A reference to a hash table.
 Args    :
</pre>
