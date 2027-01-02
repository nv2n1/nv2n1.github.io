---
title: "Cucumber::TagExpressions::Node(3)"
name: "cucumber-tagexpressions-node"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cucumber-tagexpressions-node/"
description: "Cucumber::TagExpressions::Node – Cucumber Tag expression components"
---

<p>Cucumber::TagExpressions::Node – Cucumber Tag expression components</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cucumber::TagExpressions;
  my $expr = Cucumber::TagExpressions-&gt;parse( '@a and @b' );
  if ( $expr-&gt;evaluate( qw/x y z/ ) ) {
     say "The evaluation returned false";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module defines the components making up the tag expressions.</p> <h2>METHODS</h2> <h3>evaluate( @tags )</h3>
<p>Returns &quot;true&quot; when the tag set specified in $tags satisfies the condition(s) of the expression, &quot;false&quot; otherwise.</p>
<p>@tags can be a list of tags to be used in the expression. It can also be a reference to a hash with the keys being the tags and the values being considered boolean values indicating whether the tag (key) is considered part of the tagset (true) or not (false).</p> <h3>stringify</h3>
<p>Returns a string representation of the expression node.</p> <h2>NODE CLASSES</h2> <h3>Cucumber::TagExpressions::LiteralNode</h3>
<p><i>DESCRIPTION</i></p>
<p>This node class returns &quot;true&quot; if the literal tag is specified as part of the tag-list in the expression evaluation.</p>
<p><i>ATTRIBUTES</i></p>
<p>tag</p>
<p>The tag to test presence for.</p> <h3>Cucumber::TagExpressions::AndNode</h3>
<p><i>DESCRIPTION</i></p>
<p>This node class type evaluates one or more sub-expressions (&quot;terms&quot;) and returns &quot;false&quot; if any of the terms does. It returns &quot;true&quot; if all of the terms return &quot;true&quot;.</p>
<p><i>ATTRIBUTES</i></p>
<p>terms</p>
<p>The sub-expressions to evaluate.</p> <h3>Cucumber::TagExpressions::OrNode</h3>
<p><i>DESCRIPTION</i></p>
<p>This node class type evaluates one or more sub-expressions (&quot;terms&quot;) and returns &quot;true&quot; if any of the terms does. It returns &quot;false&quot; if all of the terms return &quot;false&quot;.</p>
<p><i>ATTRIBUTES</i></p>
<p>terms</p>
<p>The sub-expressions to evaluate.</p> <h3>Cucumber::TagExpressions::NotNode</h3>
<p><i>DESCRIPTION</i></p>
<p>This class wraps one of the other node class types, negating its result on evaluation.</p>
<p><i>ATTRIBUTES</i></p>
<p>expression</p>
<p>The wrapped node class instance for which to negate the result.</p> <h3>Cucumber::TagExpressions::ExpressionNode</h3>
<p><i>DESCRIPTION</i></p>
<p>This class models the outer-most node in the tag expression; it wraps all other nodes and is the entry-point for tag expression evaluation.</p>
<p><i>ATTRIBUTES</i></p>
<p>sub_expression</p>
<p>An instance of one of the other node class types.</p> <h2>LICENSE</h2>
<p>Please see the included LICENSE for the canonical version. In summary:</p>
<p>The MIT License (MIT)</p>

<pre>  Copyright (c) 2021 Erik Huelsmann
  Copyright (c) 2021 Cucumber Ltd
</pre>
<p>This work is loosely derived from prior work of the same library for Ruby, called &quot;cucumber-messages&quot;.</p>
