---
title: "MooseX::ArrayRef(3)"
name: "moosex-arrayref"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-arrayref/"
description: "MooseX::ArrayRef – blessed arrayrefs with Moose"
---

<p>MooseX::ArrayRef – blessed arrayrefs with Moose</p> <h2>SYNOPSIS</h2>
<pre><code>  {
    package Local::Person;
    use Moose;
    has name =&gt; (
      is    =&gt; 'ro',
      isa   =&gt; 'Str',
    );
    __PACKAGE__-&gt;meta-&gt;make_immutable;
  }
  
  {
    package Local::Marriage;
    use MooseX::ArrayRef;
    has husband =&gt; (
      is    =&gt; 'ro',
      isa   =&gt; 'Local::Person',
    );
    has wife =&gt; (
      is    =&gt; 'ro',
      isa   =&gt; 'Local::Person',
    );
    __PACKAGE__-&gt;meta-&gt;make_immutable;
  }
  
  my $marriage = Local::Marriage-&gt;new(
    wife      =&gt; Local::Person-&gt;new(name =&gt; 'Alex'),
    husband   =&gt; Local::Person-&gt;new(name =&gt; 'Sam'),
  );
  
  use Data::Dumper;
  use Scalar::Util qw(reftype);
  print reftype($marriage), "\n";   # 'ARRAY'
  print Dumper($marriage);</code></pre><h2>DESCRIPTION</h2>
<p>Objects implemented with arrayrefs rather than hashrefs are often faster than those implemented with hashrefs. Moose's default object implementation is hashref based. Can we go faster?</p>
<p>Simply &quot;use MooseX::ArrayRef&quot; instead of &quot;use Moose&quot;, but note the limitations in the section below.</p>
<p>The current implementation is mostly a proof of concept, but it does mostly seem to work.</p> <h2>BUGS AND LIMITATIONS</h2> <h3>Limitations on Speed</h3>
<p>The accessors for mutable classes not significantly faster than Moose's traditional hashref-based objects. For immutable classes, the speed up is bigger</p>

<pre>               Rate  HashRef_M ArrayRef_M  HashRef_I ArrayRef_I
  HashRef_M  1016/s         --        -1%       -48%       -55%
  ArrayRef_M 1031/s         1%         --       -47%       -54%
  HashRef_I  1953/s        92%        89%         --       -13%
  ArrayRef_I 2257/s       122%       119%        16%         --
</pre> <h3>Limitations on Mutability</h3>
<p>Things will probably break if you try to modify classes, add roles, etc &quot;on the fly&quot;. Make your classes immutable before instantiating even a single object.</p> <h3>Limitations on Inheritance</h3>
<p>Inheritance isn't easy to implement with arrayrefs. The current implementation suffers from the following limitations:</p>
<ul> <li>Single inheritance only. <p>You cannot extend multiple parent classes.</p> </li> <li>Inherit from other MooseX::ArrayRef classes only. <p>A MooseX::ArrayRef class cannot extend a non-MooseX::ArrayRef class. Even non-Moose classes which are implemented using arrayrefs. (Of course, all Moose classes inherit from Moose::Object too, which is just fine.)</p> </li>
</ul>
<p>Note that delegation (via Moose's &quot;handles&quot;) is often a good alternative to inheritance.</p> <h3>Issue Tracker</h3>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooseX-ArrayRef&gt;.</p> <h2>SEE ALSO</h2>
<p>Moose, MooseX::GlobRef, MooseX::InsideOut.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
