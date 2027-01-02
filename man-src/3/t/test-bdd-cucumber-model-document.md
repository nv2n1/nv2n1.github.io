---
title: "Test::BDD::Cucumber::Model::Document(3)"
name: "test-bdd-cucumber-model-document"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-document/"
description: "Test::BDD::Cucumber::Model::Document – Model to represent a feature file on disk or in memory"
---

<p>Test::BDD::Cucumber::Model::Document – Model to represent a feature file on disk or in memory</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Model to represent a feature file on disk or in memory</p> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>The filename from which the document was loaded.</p> <h3>content</h3>
<p>The file contents, as a string</p> <h3>lines</h3>
<p>The file contents, as an arrayref of Test::BDD::Cucumber::Model::Line objects</p> <h2>OTHER</h2> <h3>BUILD</h3>
<p>The instantiation populates lines() by splitting the input on newlines.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
