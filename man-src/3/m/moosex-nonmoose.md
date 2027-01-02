---
title: "MooseX::NonMoose(3)"
name: "moosex-nonmoose"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-nonmoose/"
description: "MooseX::NonMoose – easy subclassing of non-Moose classes"
---

<p>MooseX::NonMoose – easy subclassing of non-Moose classes</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>SYNOPSIS</h2>
<pre><code>  package Term::VT102::NBased;
  use Moose;
  use MooseX::NonMoose;
  extends 'Term::VT102';
  has [qw/x_base y_base/] =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Int',
      default =&gt; 1,
  );
  around x =&gt; sub {
      my $orig = shift;
      my $self = shift;
      $self-&gt;$orig(@_) + $self-&gt;x_base - 1;
  };
  # ... (wrap other methods)
  no Moose;
  # no need to fiddle with inline_constructor here
  __PACKAGE__-&gt;meta-&gt;make_immutable;
  my $vt = Term::VT102::NBased-&gt;new(x_base =&gt; 0, y_base =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;MooseX::NonMoose&quot; allows for easily subclassing non-Moose classes with Moose, taking care of the annoying details connected with doing this, such as setting up proper inheritance from Moose::Object and installing (and inlining, at &quot;make_immutable&quot; time) a constructor that makes sure things like &quot;BUILD&quot; methods are called. It tries to be as non-intrusive as possible - when this module is used, inheriting from non-Moose classes and inheriting from Moose classes should work identically, aside from the few caveats mentioned below. One of the goals of this module is that including it in a Moose::Exporter-based package used across an entire application should be possible, without interfering with classes that only inherit from Moose modules, or even classes that don't inherit from anything at all.</p>
<p>There are several ways to use this module. The most straightforward is to just &quot;use MooseX::NonMoose;&quot; in your class; this should set up everything necessary for extending non-Moose modules. MooseX::NonMoose::Meta::Role::Class and MooseX::NonMoose::Meta::Role::Constructor can also be applied to your metaclasses manually, either by passing a &quot;-traits&quot; option to your &quot;use Moose;&quot; line, or by applying them using Moose::Util::MetaRole in a Moose::Exporter-based package. MooseX::NonMoose::Meta::Role::Class is the part that provides the main functionality of this module; if you don't care about inlining, this is all you need to worry about. Applying MooseX::NonMoose::Meta::Role::Constructor as well will provide an inlined constructor when you immutabilize your class.</p>
<p>&quot;MooseX::NonMoose&quot; allows you to manipulate the argument list that gets passed to the superclass constructor by defining a &quot;FOREIGNBUILDARGS&quot; method. This is called with the same argument list as the &quot;BUILDARGS&quot; method, but should return a list of arguments to pass to the superclass constructor. This allows &quot;MooseX::NonMoose&quot; to support superclasses whose constructors would get confused by the extra arguments that Moose requires (for attributes, etc.)</p>
<p>Not all non-Moose classes use &quot;new&quot; as the name of their constructor. This module allows you to extend these classes by explicitly stating which method is the constructor, during the call to &quot;extends&quot;. The syntax looks like this:</p>

<pre>  extends 'Foo' =&gt; { -constructor_name =&gt; 'create' };
</pre>
<p>similar to how you can already pass &quot;-version&quot; in the &quot;extends&quot; call in a similar way.</p> <h2>BUGS/CAVEATS</h2>
<ul> <li>The reference that the non-Moose class uses as its instance type <b>must</b> match the instance type that Moose is using. Moose's default instance type is a hashref, but other modules exist to make Moose use other instance types. MooseX::InsideOut is the most general solution - it should work with any class. For globref-based classes in particular, MooseX::GlobRef will also allow Moose to work. For more information, see the &quot;032-moosex-insideout&quot; and &quot;033-moosex-globref&quot; tests bundled with this dist.</li> <li>Modifying your class' @ISA after an initial &quot;extends&quot; call will potentially cause problems if any of those new entries in the @ISA override the constructor. &quot;MooseX::NonMoose&quot; wraps the nearest new() method at the time &quot;extends&quot; is called and will not see any other new() methods in the @ISA hierarchy.</li> <li>Completely overriding the constructor in a class using &quot;MooseX::NonMoose&quot; (i.e. using &quot;sub new { ... }&quot;) currently doesn't work, although using method modifiers on the constructor should work identically to normal Moose classes.</li>
</ul>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/uperl/moosex-nonmoose/issues&gt;.</p> <h2>SEE ALSO</h2>
<ul> <li>&quot;How do I make non-Moose constructors work with Moose?&quot; in Moose::Manual::FAQ</li> <li>MooseX::Alien <p>serves the same purpose, but with a radically different (and far more hackish) implementation.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc MooseX::NonMoose
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/MooseX-NonMoose&gt;</p> </li> <li>Github <p>&lt;https://github.com/uperl/moosex-nonmoose&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooseX-NonMoose&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Original author: Jesse Luehrs &lt;doy@tozt.net&gt;</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009-2025 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
