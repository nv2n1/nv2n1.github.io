---
title: "Bio::OntologyIO(3)"
name: "bio-ontologyio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontologyio/"
description: "Bio::OntologyIO – Parser factory for Ontology formats"
---

<p>Bio::OntologyIO – Parser factory for Ontology formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::OntologyIO;
    my $parser = Bio::OntologyIO-&gt;new(-format =&gt; "go",
                                      -file=&gt; $file);
    while(my $ont = $parser-&gt;next_ontology()) {
         print "read ontology ",$ont-&gt;name()," with ",
               scalar($ont-&gt;get_root_terms)," root terms, and ",
               scalar($ont-&gt;get_leaf_terms)," leaf terms\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is the parser factory for different ontology sources and formats. Conceptually, it is very similar to Bio::SeqIO, but the difference is that the chunk of data returned as an object is an entire ontology.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $parser = Bio::OntologyIO-&gt;new(-format =&gt; 'go', @args);
 Function: Returns a stream of ontologies opened on the specified input
           for the specified format.
 Returns : An ontology parser (an instance of Bio::OntologyIO) initialized
           for the specified format.
 Args    : Named parameters. Common parameters are
              -format    - the format of the input; the following are
                           presently supported:
                  goflat: DAG-Edit Gene Ontology flat files
                  go    : synonymous to goflat
                  soflat: DAG-Edit Sequence Ontology flat files
                  so    : synonymous to soflat
                  simplehierarchy: text format with one term per line
                          and indentation giving the hierarchy
                  evoc  : synonymous to simplehierarchy
                  interpro: InterPro XML
                  interprosax: InterPro XML - this is actually not a
                          Bio::OntologyIO compliant parser; instead it
                          persists terms as they are encountered.
                          L&lt;Bio::OntologyIO::Handlers::InterPro_BioSQL_Handler&gt;
                  obo   : OBO format style from Gene Ontology Consortium
              -file      - the file holding the data
              -fh        - the stream providing the data (-file and -fh are
                          mutually exclusive)
              -ontology_name - the name of the ontology
              -engine    - the L&lt;Bio::Ontology::OntologyEngineI&gt; object
                          to be reused (will be created otherwise); note
                          that every L&lt;Bio::Ontology::OntologyI&gt; will
                          qualify as well since that one inherits from the
                          former.
              -term_factory - the ontology term factory to use. Provide a
                          value only if you know what you are doing.
           DAG-Edit flat file parsers will usually also accept the
           following parameters.
              -defs_file - the name of the file holding the term
                          definitions
              -files     - an array ref holding the file names (for GO,
                          there will usually be 3 files: component.ontology,
                          function.ontology, process.ontology)
           Other parameters are specific to the parsers.
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $parser-&gt;format()
 Function: Get the ontology format
 Returns : ontology format
 Args    : none
</pre> <h3>next_ontology</h3>
<pre> Title   : next_ontology
 Usage   : $ont = $stream-&gt;next_ontology()
 Function: Reads the next ontology object from the stream and returns it.
 Returns : a L&lt;Bio::Ontology::OntologyI&gt; compliant object, or undef at the
           end of the stream
 Args    : none
</pre> <h3>term_factory</h3>
<pre> Title   : term_factory
 Usage   : $obj-&gt;term_factory($newval)
 Function: Get/set the ontology term factory to use.
           As a user of this module it is not necessary to call this
           method as there will be default. In order to change the
           default, the easiest way is to instantiate
           L&lt;Bio::Ontology::TermFactory&gt; with the proper -type
           argument. Most if not all parsers will actually use this
           very implementation, so even easier than the aforementioned
           way is to simply call
           $ontio-&gt;term_factory-&gt;type(&quot;Bio::Ontology::MyTerm&quot;).
 Example :
 Returns : value of term_factory (a Bio::Factory::ObjectFactoryI object)
 Args    : on set, new value (a Bio::Factory::ObjectFactoryI object, optional)
</pre> <h2>Private Methods</h2>
<pre>  Some of these are actually 'protected' in OO speak, which means you
  may or will want to utilize them in a derived ontology parser, but
  you should not call them from outside.
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL OntologyIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre>
