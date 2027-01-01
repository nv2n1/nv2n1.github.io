---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitConstantPragma(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitconstantpragma"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitconstantpragma/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitConstantPragma – Don't \"use constant FOO => 15\"."
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitConstantPragma – Don't &quot;use constant FOO =&gt; 15&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Named constants are a good thing. But don't use the &quot;constant&quot; pragma because barewords don't interpolate. Instead use the Readonly module.</p>

<pre>  use constant FOOBAR =&gt; 42;  #not ok
  use Readonly;
  Readonly my $FOOBAR =&gt; 42;  #ok
  Readonly::Scalar my $FOOBAR =&gt; 42;  #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
