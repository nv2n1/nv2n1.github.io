---
title: "Test::BDD::Cucumber::Parser(3)"
name: "test-bdd-cucumber-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-parser/"
description: "Test::BDD::Cucumber::Parser – Parse Feature files"
---

<p>Test::BDD::Cucumber::Parser – Parse Feature files</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Parse Feature files in to a set of data classes</p> <h2>SYNOPSIS</h2>
<pre><code> # Returns a Test::BDD::Cucumber::Model::Feature object
 my $feature = Test::BDD::Cucumber::Parser-&gt;parse_file(
    't/data/features/basic_parse.feature' );</code></pre><h2>METHODS</h2> <h3>parse_string</h3> <h3>parse_file</h3>
<p>Both methods accept a single string as their argument, and return a Test::BDD::Cucumber::Model::Feature object on success.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
