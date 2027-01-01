---
title: "Bio::OntologyIO::obo(3)"
name: "bio-ontologyio-obo"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontologyio-obo/"
description: "Bio::OntologyIO::obo – parser for OBO flat-file format"
---

<p>Bio::OntologyIO::obo – parser for OBO flat-file format</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::OntologyIO;
  # do not use directly -- use via Bio::OntologyIO
  my $parser = Bio::OntologyIO-&gt;new
        ( -format =&gt; "obo",
          -file   =&gt;  "gene_ontology.obo");
  while(my $ont = $parser-&gt;next_ontology()) {
  print "read ontology ",$ont-&gt;name()," with ",
               scalar($ont-&gt;get_root_terms), " root terms, and ",
               scalar($ont-&gt;get_all_terms),  " total terms, and ",
               scalar($ont-&gt;get_leaf_terms), " leaf terms\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Parser for OBO flat-file format. 'obo' example:</p>

<pre> format-version: 1.2
 ontology: so/dev/externalDerived
 property_value: owl:versionInfo &quot;$Revision: 80 $&quot; xsd:string
 default-namespace: SO
 [Term]
 id: SO_0000343
 name: match
 def: &quot;A region of sequence, aligned to another sequence.&quot; []
 [Term]
 id: SO_0000039
 name: match_part
 def: &quot;A part of a match.&quot; []
 is_a: SO_0000343
</pre>
<p>Specification: &lt;http://www.geneontology.org/GO.format.obo-1_2.shtml&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Sohel Merchant</p>
<p>Email: s-merchant@northwestern.edu</p>
<p>Address:</p>

<pre>  Northwestern University
  Center for Genetic Medicine (CGM), dictyBase
  Suite 1206,
  676 St. Clair st
  Chicago IL 60611
</pre> <h3>CONTRIBUTOR</h3>
<pre> Hilmar Lapp, hlapp at gmx.net
 Chris Mungall, cjm at fruitfly.org
 Brian Osborne, briano@bioteam.net
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $parser = Bio::OntologyIO-&gt;new(
                             -format =&gt; &quot;obo&quot;,
                             -file =&gt; &quot;gene_ontology.obo&quot;);
 Function: Creates a new dagflat parser.
 Returns : A new dagflat parser object, implementing Bio::OntologyIO.
 Args    : -file      =&gt; a single ontology flat file holding the
                         terms, descriptions and relationships
           -ontology_name =&gt; the name of the ontology; if not specified the
                          parser will assign the name of the ontology as the
                          default-namespace header value from the OBO file.
           -engine     =&gt; the Bio::Ontology::OntologyEngineI object
                          to be reused (will be created otherwise); note
                          that every Bio::Ontology::OntologyI will
                          qualify as well since that one inherits from the
                          former.
</pre>
<p>See Bio::OntologyIO.</p> <h3>ontology_name</h3>
<pre> Title   : ontology_name
 Usage   : $obj-&gt;ontology_name($newval)
 Function: Get/set the name of the ontology parsed by this module.
 Example :
 Returns : value of ontology_name (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>parse</h3>
<pre> Title   : parse()
 Usage   : $parser-&gt;parse();
 Function: Parses the files set with &quot;new&quot; or with methods
           defs_file and _flat_files.
           Normally you should not need to call this method as it will
           be called automatically upon the first call to
           next_ontology().
 Returns : Bio::Ontology::OntologyEngineI
 Args    :
</pre> <h3>next_ontology</h3>
<pre> Title   : next_ontology
 Usage   :
 Function: Get the next available ontology from the parser. This is the
           method prescribed by Bio::OntologyIO.
 Example :
 Returns : An object implementing Bio::Ontology::OntologyI, and nothing if
           there is no more ontology in the input.
 Args    :
</pre> <h3>close</h3>
<pre> Title   : close
 Usage   :
 Function: Closes this ontology stream and associated file handles.
           Clients should call this method especially when they write
           ontologies.
           We need to override this here in order to close the file
           handle for the term definitions file.
 Example :
 Returns : none
 Args    : none
</pre>
