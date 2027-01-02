---
title: "Test::BDD::Cucumber::Model::Line(3)"
name: "test-bdd-cucumber-model-line"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-line/"
description: "Test::BDD::Cucumber::Model::Line – Model to represent a line in a feature file"
---

<p>Test::BDD::Cucumber::Model::Line – Model to represent a line in a feature file</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Model to represent a line in a feature file</p> <h2>ATTRIBUTES</h2> <h3>number</h3>
<p>The line number this line represents</p> <h3>document</h3>
<p>The Test::BDD::Cucumber::Model::Document object this line belongs to.</p> <h3>raw_content</h3>
<p>The content of the line, unmodified</p> <h2>METHODS</h2> <h3>indent</h3>
<p>Returns the number of preceding spaces before content on a line</p> <h3>content</h3>
<p>Returns the line's content, with the indentation stripped</p> <h3>content_remove_indentation</h3>
<p>Accepts an int of number of spaces, and returns the content with exactly that many preceding spaces removed.</p> <h3>debug_summary</h3>
<p>Returns a string with the filename and line number</p> <h3>filename</h3>
<p>Returns either the filename, or the string &quot;[String]&quot; if the document was loaded from a string</p> <h3>is_blank</h3> <h3>is_comment</h3>
<p>Return true if the line is either blank, or is a comment.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
