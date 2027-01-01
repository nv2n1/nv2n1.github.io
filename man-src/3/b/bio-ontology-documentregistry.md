---
title: "Bio::Ontology::DocumentRegistry(3)"
name: "bio-ontology-documentregistry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-documentregistry/"
description: "Bio::Ontology::DocumentRegistry – Keep track of where to find ontologies. Allows lookups by name."
---

<p>Bio::Ontology::DocumentRegistry – Keep track of where to find ontologies. Allows lookups by name.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $registry = Bio::Ontology::DocumentRegistry-&gt;get_instance();
  my($ont,$def,$fmt) = $registry-&gt;documents('Sequence Ontology');
  my $io = Bio::OntologyIO-&gt;new(-url =&gt; $ont,
                                -defs_url =&gt; $def,
                                -format =&gt; $fmt);
  my $so = $io-&gt;next_ontology();
  #...</code></pre><h2>DESCRIPTION</h2>
<p>Do not use this directly, use Bio::Ontology::OntologyStore instead. Bio::Ontology::OntologyStore uses Bio::Ontology::DocumentRegistry to load and cache ontologies as object graphs, you can just ask it for what you want by name. See Bio::Ontology::OntologyStore for details.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Allen Day</h2>
<p>Email allenday@ucla.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_instance</h3>
<pre> Title   : get_instance
 Usage   : my $singleton = Bio::Ontology::DocumentRegistry-&gt;get_instance();
 Function: constructor
 Returns : The Bio::Ontology::DocumentRegistry singleton.
 Args    : None
 Usage
</pre> <h3>documents</h3>
<pre> Title   : documents
 Usage   : my($ontology_url, $definitions_url, $format) = $obj-&gt;documents('Sequence Ontology');
 Function: Maps an ontology name to a list of (local or) remote URIs where the
           files can be located.
 Returns : A 3-item list:
           (1) URI for the ontology file
           (2) URI for the ontology definitions file
           (3) format of the files (dagedit, obo, etc)
 Args    : Name of an ontology, e.g. 'Sequence Ontology', or 'Cellular Component
           (Gene Ontology)'
</pre>
