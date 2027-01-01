---
title: "Bio::OntologyIO::InterProParser(3)"
name: "bio-ontologyio-interproparser"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontologyio-interproparser/"
description: "Bio::OntologyIO::InterProParser – Parser for InterPro xml files."
---

<p>Bio::OntologyIO::InterProParser – Parser for InterPro xml files.</p> <h2>SYNOPSIS</h2>
<pre><code>    # don't use this module directly - use Bio::OntologyIO with instead
    my $ipp = Bio::OntologyIO-&gt;new( -format  =&gt; 'interpro',
                                    -file    =&gt; 't/data/interpro.xml',
                                    -ontology_engine =&gt; 'simple' );</code></pre><h2>DESCRIPTION</h2>
<pre>  Use InterProParser to parse InterPro files in xml format. Typical
  use is the interpro.xml file published by EBI. The xml records
  should follow the format described in interpro.dtd, although the dtd
  file is not needed, and the XML file will not be validated against it.
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Peter Dimitrov</h2>
<p>Email dimitrov@gnf.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   :
 Function: Initializes objects needed for parsing.
 Example : $ipp = Bio::OntologyIO::InterProParser-&gt;new( 
                                  -file =&gt; 't/data/interpro.xml',
                                  -ontology_engine =&gt; 'simple' )
 Returns : Object of class Bio::OntologyIO::InterProParser.
 Args    :
  -file            - file name
  -ontology_engine - type of ontology engine. Should satisfy the
                     OntologyEngine interface requirements. Currently
                     the only option is 'simple'. In the future
                     Graph.pm based engine will be added to the
                     choices.
</pre> <h3>parse</h3>
<pre> Title   : parse
 Usage   :
 Function: Performs the actual parsing.
 Example : $ipp-&gt;parse();
 Returns : 
 Args    :
</pre> <h3>next_ontology</h3>
<pre> Title   : next_ontology
 Usage   : $ipp-&gt;next_ontology()
 Function: Parses the input file and returns the next InterPro ontology
           available.
           Usually there will be only one ontology returned from an
           InterPro XML input.
 Example : $ipp-&gt;next_ontology();
 Returns : Returns the ontology as a Bio::Ontology::OntologyEngineI
           compliant object.
 Args    :
</pre>
<p>See Bio::Ontology::OntologyEngineI.</p> <h3>_is_parsed</h3>
<pre> Title   : _is_parsed
 Usage   : $obj-&gt;_is_parsed($newval)
 Function: 
 Example : 
 Returns : value of _is_parsed (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>secondary_accessions_map</h3>
<pre> Title   : secondary_accessions_map
 Usage   : $obj-&gt;secondary_accessions_map()
 Function: This method is merely for convenience, and one should
           normally use the InterProTerm secondary_ids method to
           access the secondary accessions.
 Example : $map = $interpro_parser-&gt;secondary_accessions_map;
 Returns : Reference to a hash that maps InterPro identifier to an
           array reference of secondary accessions following the 
           InterPro xml schema.
 Args    : Empty hash reference
</pre>
