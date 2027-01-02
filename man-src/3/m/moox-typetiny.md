---
title: "MooX::TypeTiny(3)"
name: "moox-typetiny"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-typetiny/"
description: "MooX::TypeTiny – Optimized type checks for Moo + Type::Tiny"
---

<p>MooX::TypeTiny – Optimized type checks for Moo + Type::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>  package Some::Moo::Class;
  use Moo;
  use MooX::TypeTiny;
  use Types::Standard qw(Int);
  has attr1 =&gt; (is =&gt; 'ro', isa =&gt; Int);</code></pre><h2>DESCRIPTION</h2>
<p>This module optimizes Moo type checks when used with Type::Tiny to perform better. It will automatically apply to isa checks and coercions that use Type::Tiny. Non-Type::Tiny isa checks will work as normal.</p>
<p>This is done by inlining the type check in a more optimal manner that is specific to Type::Tiny rather than the general mechanism Moo usually uses.</p>
<p>With this module, setters with type checks should be as fast as an equivalent check in Moose.</p>
<p>It is hoped that eventually this type inlining will be done automatically, making this module unnecessary.</p> <h2>AUTHOR</h2>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>None so far.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015 the MooX::TypeTiny &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;http://dev.perl.org/licenses/&gt;.</p>
