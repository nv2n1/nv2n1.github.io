---
title: "Test::BDD::Cucumber::Loader(3)"
name: "test-bdd-cucumber-loader"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-loader/"
description: "Test::BDD::Cucumber::Loader – Simplify loading of Step Definition and feature files"
---

<p>Test::BDD::Cucumber::Loader – Simplify loading of Step Definition and feature files</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Makes loading Step Definition files and Feature files a breeze...</p> <h2>METHODS</h2> <h3>load</h3>
<p>Accepts a path, and returns a Test::BDD::Cucumber::Executor object with the Step Definition files loaded, and a list of Test::BDD::Cucumber::Model::Feature objects.</p> <h3>load_steps</h3>
<p>Accepts an Test::BDD::Cucumber::Executor object and a string representing either a step file, or a directory containing zero or more &quot;*_steps.pl&quot; files, and loads the steps in to the executor; if you've used &quot;load&quot; we'll have already scanned the feature directory for &quot;*_steps.pl&quot; files.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
