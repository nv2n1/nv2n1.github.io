---
title: "Attean::Algebra(3)"
name: "attean-algebra"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-algebra/"
description: "Attean::Algebra – Representation of SPARQL algebra operators"
---

<p>Attean::Algebra – Representation of SPARQL algebra operators</p> <h2>VERSION</h2>
<p>This document describes Attean::Algebra version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility package that defines all the Attean query algebra classes in the Attean::Algebra namespace:</p>
<ul> <li>Attean::Algebra::Sequence</li> <li>Attean::Algebra::Join</li> <li>Attean::Algebra::LeftJoin</li> <li>Attean::Algebra::Filter</li> <li>Attean::Algebra::Union</li> <li>Attean::Algebra::Graph</li> <li>Attean::Algebra::Extend</li> <li>Attean::Algebra::Unfold</li> <li>Attean::Algebra::Minus</li> <li>Attean::Algebra::Distinct</li> <li>Attean::Algebra::Reduced</li> <li>Attean::Algebra::Slice</li> <li>Attean::Algebra::Project</li> <li>Attean::Algebra::Comparator</li> <li>Attean::Algebra::OrderBy</li> <li>Attean::Algebra::BGP</li> <li>Attean::Algebra::Service</li> <li>Attean::Algebra::Path</li> <li>Attean::Algebra::Group</li> <li>Attean::Algebra::NegatedPropertySet</li> <li>Attean::Algebra::PredicatePath</li> <li>Attean::Algebra::InversePath</li> <li>Attean::Algebra::SequencePath</li> <li>Attean::Algebra::AlternativePath</li> <li>Attean::Algebra::ZeroOrMorePath</li> <li>Attean::Algebra::OneOrMorePath</li> <li>Attean::Algebra::ZeroOrOnePath</li> <li>Attean::Algebra::Table</li> <li>Attean::Algebra::Ask</li> <li>Attean::Algebra::Construct</li> <li>Attean::Algebra::Describe</li> <li>Attean::Algebra::Load</li> <li>Attean::Algebra::Clear</li> <li>Attean::Algebra::Create</li> <li>Attean::Algebra::Add</li> <li>Attean::Algebra::Modify</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
