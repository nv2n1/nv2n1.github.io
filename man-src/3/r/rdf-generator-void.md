---
title: "RDF::Generator::Void(3)"
name: "rdf-generator-void"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-generator-void/"
description: "RDF::Generator::Void – Generate VoID descriptions based on data in an RDF model"
---

<p>RDF::Generator::Void – Generate VoID descriptions based on data in an RDF model</p> <h2>VERSION</h2>
<p>Version 0.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Generator::Void;
  use RDF::Trine::Model;
  my $mymodel   = RDF::Trine::Model-&gt;temporary_model;
  [add some data to $mymodel here]
  my $generator = RDF::Generator::Void-&gt;new(inmodel =&gt; $mymodel);
  $generator-&gt;urispace('http://example.org');
  $generator-&gt;add_endpoints('http://example.org/sparql');
  my $voidmodel = $generator-&gt;generate;</code></pre><h2>DESCRIPTION</h2>
<p>This module takes a RDF::Trine::Model object as input to the constructor, and based on the data in that model as well as data supplied by the user, it creates a new model with a VoID description of the data in the model.</p>
<p>For a description of VoID, see &lt;http://www.w3.org/TR/void/&gt;.</p> <h2>METHODS</h2> <h3>new(inmodel =&gt; $mymodel, dataset_uri =&gt; URI-&gt;new($dataset_uri), level =&gt; 1);</h3>
<p>The constructor. It can be called with two parameters, namely, &quot;inmodel&quot; which is a model we want to describe and &quot;dataset_uri&quot;, which is the URI we want to use for the description. Users should make sure it is possible to get this with HTTP. If this is not possible, you may leave this field empty so that a simple URN can be created for you as a default.</p> <h3>&quot;inmodel&quot;</h3>
<p>Read-only accessor for the model used in description creation.</p> <h3>&quot;dataset_uri&quot;</h3>
<p>Read-only accessor for the URI to the dataset.</p> <h3>Property Attributes</h3>
<p>The below attributes concern some essential properties in the VoID vocabulary. They are mostly arrays, and can be manipulated using array methods. Methods starting with &quot;all_&quot; will return an array of unique values. Methods starting with &quot;add_&quot; takes a list of values to add, and those starting with &quot;has_no_&quot; return a boolean value, false if the array is empty.</p>
<p><i>&quot;all_vocabularies&quot;</i><i>, </i><i>&quot;add_vocabularies&quot;</i><i>, </i><i>&quot;has_no_vocabularies&quot;</i><i></i></p>
<p>Methods to manipulate a list of vocabularies used in the dataset. The values should be a string that represents the URI of a vocabulary.</p>
<p><i>&quot;all_endpoints&quot;</i><i>, </i><i>&quot;add_endpoints&quot;</i><i>, </i><i>&quot;has_no_endpoints&quot;</i><i></i></p>
<p>Methods to manipulate a list of SPARQL endpoints that can be used to query the dataset. The values should be a string that represents the URI of a SPARQL endpoint.</p>
<p><i>&quot;all_titles&quot;</i><i>, </i><i>&quot;add_titles&quot;</i><i>, </i><i>&quot;has_no_titles&quot;</i><i></i></p>
<p>Methods to manipulate the titles of the datasets. The values should be RDF::Trine::Node::Literal objects, and should be set with language. Typically, you would have a value per language.</p>
<p><i>&quot;all_licenses&quot;</i><i>, </i><i>&quot;add_licenses&quot;</i><i>, </i><i>&quot;has_no_licenses&quot;</i><i></i></p>
<p>Methods to manipulate a list of licenses that regulates the use of the dataset. The values should be a string that represents the URI of a license.</p>
<p><i>&quot;urispace&quot;</i><i>, </i><i>&quot;has_urispace&quot;</i><i></i></p>
<p>This method is used to set the URI prefix string that will match the entities in your dataset. The computation of the number of entities depends on this being set. &quot;has_urispace&quot; can be used to check if it is set.</p> <h3>Running this stuff</h3>
<p><i>&quot;level&quot;</i><i>, </i><i>&quot;has_level&quot;</i><i></i></p>
<p>Set the level of detail. 0 doesn't do any statistics or heuristics, 1 has some statistics for the dataset as a whole, 2 will give some partition statistics and 3 will give subject and object counts for property partitions. Setting no level will give everything.</p>
<p><i>&quot;stats&quot;</i><i>, </i><i>&quot;clear_stats&quot;</i><i>, </i><i>&quot;has_stats&quot;</i><i></i></p>
<p>Method to compute a statistical summary for the data in the dataset, such as the number of entities, predicates, etc. &quot;clear_stats&quot; will clear the statistics and &quot;has_stats&quot; will return true if exists.</p>
<p><i>generate( [ </i><i>$model</i><i> ] )</i></p>
<p>Returns the VoID as an RDF::Trine::Model. You may pass a model with statements as argument to this method. This model may then contain arbitrary RDF that will be added to the RDF model. If you do not send a model, one will be created for you.</p> <h2>AUTHORS</h2>
<p>Kjetil Kjernsmo &quot;&lt;kjetilk@cpan.org&gt;&quot; Toby Inkster &quot;&lt;tobyink@cpan.org&gt;&quot;</p> <h2>TODO</h2>
<ul> <li>URI regexps support.</li> <li>Technical features (esp. serializations).</li> <li>Example resources and root resources.</li> <li>Data dumps.</li> <li>Subject classification.</li> <li>Method to disable heuristics.</li> <li>More heuristics.</li> <li>Linkset descriptions.</li> <li>Set URI space on partitions.</li> <li>Use CHI to cache?</li> <li>Use schema introspection to generate property attributes with MooseX::Semantic.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs you find to &lt;https://github.com/kjetilk/RDF-Generator-Void/issues&gt;</p>
<p>Note that any claim that this module will generate a void in spacetime, a wormhole, black hole, or funny philosophy is totally bogus and without any scientific merit whatsoever. The lead author has made elaborate precautions to avoid any such issues, and expects everyone to take his word for it. Oh, BTW, should it just happen anyway, it won't hurt much &lt;http://news.sciencemag.org/sciencenow/2012/03/scienceshot-one-black-hole-wont-.html&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc RDF::Generator::Void
</pre>
<p>The Perl and RDF community website is at &lt;http://www.perlrdf.org/&gt; where you can also find a mailing list to direct questions to.</p>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RDF-Generator-Void&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RDF-Generator-Void&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/module/RDF::Generator::Void&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to Konstantin Baierer for help with RDF::Generator::Void::Meta::Attribute::ObjectList.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Toby Inkster. Copyright 2012,2013,2016 Kjetil Kjernsmo.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
