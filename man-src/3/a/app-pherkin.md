---
title: "App::pherkin(3)"
name: "app-pherkin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pherkin/"
description: "App::pherkin – Run Cucumber tests from the command line"
---

<p>App::pherkin – Run Cucumber tests from the command line</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>SYNOPSIS</h2>
<pre><code> pherkin
 pherkin some/path/features/</code></pre><h2>DESCRIPTION</h2>
<p>&quot;pherkin&quot; will search the directory specified (or &quot;./features/&quot;) for feature files (any file matching &quot;*.feature&quot;) and step definition files (any file matching &quot;*_steps.pl&quot;), loading the step definitions and then executing the features.</p>
<p>Steps that pass will be printed in green, those that fail in red, and those for which there is no step definition as yellow (for TODO), assuming you're using the default output harness.</p> <h2>METHODS</h2> <h3>run</h3>
<p>The &quot;App::pherkin&quot; class, which is what the &quot;pherkin&quot; command uses, makes use of the run() method, which accepts currently a single path as a string, or nothing.</p>
<p>Returns a Test::BDD::Cucumber::Model::Result object for all steps run.</p> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
