---
title: "MooseX::UndefTolerant(3)"
name: "moosex-undeftolerant"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-undeftolerant/"
description: "MooseX::UndefTolerant – Make your attribute(s) tolerant to undef initialization"
---

<p>MooseX::UndefTolerant – Make your attribute(s) tolerant to undef initialization</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class;
  use Moose;
  use MooseX::UndefTolerant;
  has 'name' =&gt; (
    is =&gt; 'ro',
    isa =&gt; 'Str',
    predicate =&gt; 'has_name'
  );
  # Meanwhile, under the city...
  # Doesn't explode
  my $class = My::Class-&gt;new(name =&gt; undef);
  $class-&gt;has_name # False!</code></pre><p>Or, if you only want one attribute to have this behaviour:</p><pre><code>  package My:Class;
  use Moose;
  use MooseX::UndefTolerant::Attribute;
  has 'bar' =&gt; (
      traits =&gt; [ qw(MooseX::UndefTolerant::Attribute)],
      is =&gt; 'ro',
      isa =&gt; 'Num',
      predicate =&gt; 'has_bar'
  );</code></pre><h2>DESCRIPTION</h2>
<p>Loading this module in your Moose class makes initialization of your attributes tolerant of undef. If you specify the value of undef to any of the attributes they will not be initialized, effectively behaving as if you had not provided a value at all.</p>
<p>You can also apply the 'UndefTolerant' trait to individual attributes. See MooseX::UndefTolerant::Attribute for details.</p>
<p>There will be no change in behaviour to any attribute with a type constraint that accepts undef values (for example &quot;Maybe&quot; types), as it is presumed that since the type is already &quot;undef tolerant&quot;, there is no need to avoid initializing the attribute value with &quot;undef&quot;.</p>
<p>As of Moose 1.9900, this module can also be used in a role, in which case all of that role's attributes will be undef-tolerant.</p> <h2>MOTIVATION</h2>
<p>I often found myself in this quandary:</p>

<pre>  package My:Class;
  use Moose;
  has 'foo' =&gt; (
    is =&gt; 'ro',
    isa =&gt; 'Str',
  );
  # ... then
  my $foo = ... # get the param from something
  my $class = My:Class-&gt;new(foo =&gt; $foo, bar =&gt; 123);
</pre>
<p>What if foo is undefined? I didn't want to change my attribute to be Maybe[Str] and I still want my predicate (&quot;has_foo&quot;) to work. The only real solution was:</p>

<pre>  if(defined($foo)) {
    $class = My:Class-&gt;new(foo =&gt; $foo, bar =&gt; 123);
  } else {
    $class = My:Class-&gt;new(bar =&gt; 123);
  }
</pre>
<p>Or some type of codemulch using ternary conditionals. This module allows you to make your attributes more tolerant of undef so that you can keep the first example: have your cake and eat it too!</p> <h2>PER ATTRIBUTE</h2>
<p>See MooseX::UndefTolerant::Attribute.</p> <h2>CAVEATS</h2>
<p>This extension does not currently work in immutable classes when applying the trait to some (but not all) attributes in the class. This is because the inlined constructor initialization code currently lives in Moose::Meta::Class, not Moose::Meta::Attribute. The good news is that this is expected to be changing shortly.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to the crew in #moose who talked me through this module:</p>

<p>Hans Dieter Pearcey (confound) Jesse Luehrs (doy) Tomas Doran (t0m) Dylan Hardison (dylan) Jay Shirley (jshirley) Mike Eldridge (diz)</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-UndefTolerant&gt; (or bug-MooseX-UndefTolerant@rt.cpan.org &lt;mailto:bug-MooseX-UndefTolerant@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat at cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Cory G Watson &lt;gphat@cpan.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Chris Andrews &lt;chrisandrews@venda.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
