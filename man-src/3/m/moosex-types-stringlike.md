---
title: "MooseX::Types::Stringlike(3)"
name: "moosex-types-stringlike"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-stringlike/"
description: "MooseX::Types::Stringlike – Moose type constraints for strings or string-like objects"
---

<p>MooseX::Types::Stringlike – Moose type constraints for strings or string-like objects</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Moose;
  use MooseX::Types::Stringlike qw/Stringlike Stringable ArrayRefOfStringlike ArrayRefOfStringable/;
  has path =&gt; (
    is =&gt; 'ro',
    isa =&gt; Stringlike,
    coerce =&gt; 1
  );
  has stringable_object =&gt; (
    is =&gt; 'ro',
    isa =&gt; Stringable,
  );
  has paths =&gt; (
    is =&gt; 'ro',
    isa =&gt; ArrayRefOfStringlike,
    coerce =&gt; 1
  );
  has stringable_objects =&gt; (
    is =&gt; 'ro',
    isa =&gt; ArrayRefOfStringable,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a more general version of the &quot;Str&quot; type. If coercions are enabled, it will accepts objects that overload stringification and coerces them into strings.</p> <h2>SUBTYPES</h2>
<p>This module uses MooseX::Types to define the following subtypes.</p> <h3>Stringlike</h3>
<p>&quot;Stringlike&quot; is a subtype of &quot;Str&quot;. It can coerce &quot;Stringable&quot; objects into a string.</p> <h3>Stringable</h3>
<p>&quot;Stringable&quot; is a subtype of &quot;Object&quot; where the object has overloaded stringification.</p> <h3>ArrayRefOfStringlike</h3>
<p>&quot;ArrayRefStringlike&quot; is a subtype of &quot;ArrayRef[Str]&quot;. It can coerce &quot;ArrayRefOfStringable&quot; objects into an arrayref of strings.</p> <h3>ArrayRefOfStringable</h3>
<p>&quot;ArrayRefOfStringable&quot; is a subtype of &quot;ArrayRef[Object]&quot; where the objects have overloaded stringification.</p> <h2>SEE ALSO</h2>
<ul> <li>Moose::Manual::Types</li> <li>MooseX::Types</li> <li>MooseX::Types::Moose</li>
</ul> <h2>ACKNOWLEDGMENTS</h2>
<p>Thank you to Dagfinn Ilmari Mannsåker for the idea on IRC that led to this module.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/MooseX-Types-Stringlike/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/MooseX-Types-Stringlike&gt;</p>

<pre>  git clone https://github.com/dagolden/MooseX-Types-Stringlike.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
