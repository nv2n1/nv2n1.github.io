---
title: "Attean::API::TermOrVariable(3)"
name: "attean-api-termorvariable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-termorvariable/"
description: "Attean::API::TermOrVariable – Role representing terms and variables"
---

<p>Attean::API::TermOrVariable – Role representing terms and variables</p> <h2>VERSION</h2>
<p>This document describes Attean::API::TermOrVariable version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role that both terms and variables consume, and is used as a constraint for nodes in triple and quad patterns.</p> <h2>METHODS</h2>
<dl> 
<dt>equals( $other )</dt> 
<dd>Returns true if the referent and $other are value-equal, false otherwise.</dd> 
<dt>&quot;is_bound&quot;</dt> 
<dd>Returns true if the referent is bound. Note that in pattern matching, &quot;undef&quot; may also be used, so typically, you would need to check  <pre>  if (defined($term) &amp;&amp; $term-&gt;is_bound) { ...
    </pre> <p>to check.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
