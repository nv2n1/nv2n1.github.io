---
title: "RDF::Generator::Void::Stats(3)"
name: "rdf-generator-void-stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-generator-void-stats/"
description: "RDF::Generator::Void::Stats – Generate statistics needed for good VoID descriptions"
---

<p>RDF::Generator::Void::Stats – Generate statistics needed for good VoID descriptions</p> <h2>SYNOPSIS</h2>
<p>Typically called for you by RDF::Generator::Void as:</p><pre><code>  my $stats = RDF::Generator::Void::Stats-&gt;new(generator =&gt; $self);</code></pre><h3>METHODS</h3><p>"BUILD"</p><p>Called by Moose to initialize an object.</p><p>"generator"</p><p>Parameter to the constructor, to pass a RDF::Generator::Void object.</p><p>"vocabularies"</p><p>A hashref used to find common vocabularies in the data.</p><p>"entities"</p><p>The number of distinct entities, as defined in the specification.</p><p>"properties"</p><p>The number of distinct properties, as defined in the specification.</p><p>"subjects"</p><p>The number of distinct subjects, as defined in the specification.</p><p>"objects"</p><p>The number of distinct objects, as defined in the specification.</p><p>"propertyPartitions"</p><p>A hashref containing the number of triples for each property.</p><p>"classPartitions"</p><p>A hashref containing the number of triples for each class.</p><h2>FURTHER DOCUMENTATION</h2>
<p>Please see RDF::Generator::Void for further documentation.</p> <h2>AUTHORS AND COPYRIGHT</h2>
<p>Please see RDF::Generator::Void for information about authors and copyright for this module.</p>
