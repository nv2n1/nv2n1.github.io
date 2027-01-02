---
title: "Attean::Variable(3)"
name: "attean-variable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-variable/"
description: "Attean::Variable – Pattern matching variables"
---

<p>Attean::Variable – Pattern matching variables</p> <h2>VERSION</h2>
<p>This document describes Attean::Variable version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $term = Attean::Variable-&gt;new('name');
  $term-&gt;ntriples_string; # ?name</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::Variable class represents variables for use in pattern matching. It conforms to the Attean::API::TermOrVariable role.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;value&quot;</dt> 
 
<dt>&quot;ntriples_string&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
