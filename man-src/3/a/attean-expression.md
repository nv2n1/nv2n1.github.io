---
title: "Attean::Expression(3)"
name: "attean-expression"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-expression/"
description: "Attean::Expression – SPARQL Expressions"
---

<p>Attean::Expression – SPARQL Expressions</p> <h2>VERSION</h2>
<p>This document describes Attean::Expression version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $binding = Attean::Result-&gt;new();
  my $value = Attean::ValueExpression-&gt;new( value =&gt; Attean::Literal-&gt;integer(2) );
  my $plus = Attean::BinaryExpression-&gt;new( children =&gt; [$value, $value], operator =&gt; '+' );
  my $result = $plus-&gt;evaluate($binding);
  say $result-&gt;numeric_value; # 4</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility package that defines all the Attean SPARQL expression classes consisting of logical, numeric, and function operators, constant terms, and variables. Expressions may be evaluated in the context of a Attean::API::Result object, and either return a Attean::API::Term object or throw a type error exception.</p>
<p>The expression classes are:</p>
<ul> <li>Attean::ValueExpression</li> <li>Attean::UnaryExpression</li> <li>Attean::BinaryExpression</li> <li>Attean::FunctionExpression</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
