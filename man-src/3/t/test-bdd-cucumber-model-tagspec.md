---
title: "Test::BDD::Cucumber::Model::TagSpec(3)"
name: "test-bdd-cucumber-model-tagspec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-model-tagspec/"
description: "Test::BDD::Cucumber::Model::TagSpec – Encapsulates tag selectors"
---

<p>Test::BDD::Cucumber::Model::TagSpec – Encapsulates tag selectors</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>STATUS</h2>
<p>DEPRECATED - This module's functionality has been superseded by Cucumber::TagExpressions. A module published by the Cucumber project, with cross-implementation tests to achieve overall consistency.</p> <h2>DESCRIPTION</h2>
<p>Try and deal with the crazy-sauce tagging mechanism in a sane way.</p> <h2>OVERVIEW</h2>
<p>Cucumber tags are all sortsa crazy. This appears to be a direct result of trying to shoe-horn the syntax in to something you can use on the command line. Because 'Cucumber' is the name of a gem, application, language, methodology etc etc etc look of disapproval.</p>
<p>Here is some further reading on how it's meant to work: &lt;https://github.com/cucumber/cucumber/wiki/Tags&gt;. This is obviously a little insane.</p>
<p>Here's how they work here, on a code level: You pass in a list of lists that look like Lisp expressions, with a function: &quot;and&quot;, &quot;or&quot;, or &quot;not&quot;. You can nest these to infinite complexity, but the parser is pretty inefficient, so don't do that. The &quot;not&quot; function accepts only one argument.</p>
<p><i>eg</i>:</p>
<p>@important AND @billing: &quot;&lt;[and =&quot; 'important', 'billing']&gt;&gt;</p>
<p>(@billing OR @WIP) AND @important: &quot;&lt;[ and =&quot; [ or =&gt; 'billing', 'wip' ], 'important' ]&gt;&gt;</p>
<p>Skipping both @todo and @wip tags: &quot;&lt;[ and =&quot; [ not =&gt; 'todo' ], [ not =&gt; 'wip' ] ]&gt;&gt;</p> <h2>ATTRIBUTES</h2> <h3>tags</h3>
<p>An arrayref representing a structure like the above.</p>

<pre> TagSet-&gt;new({
        tags =&gt; [ and =&gt; 'green', 'blue', [ or =&gt; 'red', 'yellow' ], [ not =&gt; 'white' ] ]
 })
</pre> <h2>METHODS</h2> <h3>filter</h3>
<p>Filter a list of Scenarios by the value of &quot;tags&quot;</p>

<pre> my @matched = $tagset-&gt;filter( @scenarios );
</pre>
<p>If &quot;tags&quot; is empty, no filtering is done.</p>
