---
title: "Cucumber::TagExpressions(3)"
name: "cucumber-tagexpressions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cucumber-tagexpressions/"
description: "Cucumber::TagExpressions – Tag expression parser"
---

<p>Cucumber::TagExpressions – Tag expression parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cucumber::TagExpressions;
  my $expr = Cucumber::TagExpressions-&gt;parse( '@a and @b' );
  if ( $expr-&gt;evaluate( qw/x y z/ ) ) {
     say "The evaluation returned false";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Cucumber tag expressions allow users to define the subset of Gherkin scenarios they want to run. This library parses the expression and returns an evaluator object which can be used to test the tags specified on a scenario against the filter expression.</p> <h2>CLASS METHODS</h2> <h3>$class-&gt;parse( $expression )</h3>
<p>Parses the string specified in $expression and returns a Cucumber::TagExpressions::ExpressionNode instance.</p> <h2>LICENSE</h2>
<p>Please see the included LICENSE for the canonical version. In summary:</p>
<p>The MIT License (MIT)</p>

<pre>  Copyright (c) 2021 Erik Huelsmann
  Copyright (c) 2021 Cucumber Ltd
</pre>
<p>This work is loosely derived from prior work of the same library for Ruby, called &quot;cucumber-tag-expressions&quot;.</p>
