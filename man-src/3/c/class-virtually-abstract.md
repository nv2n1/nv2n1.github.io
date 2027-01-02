---
title: "Class::Virtually::Abstract(3)"
name: "class-virtually-abstract"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-virtually-abstract/"
description: "Class::Virtually::Abstract – Compile-time enforcement of Class::Virtual"
---

<p>Class::Virtually::Abstract – Compile-time enforcement of Class::Virtual</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Virtual::Idaho;
  use base qw(Class::Virtually::Abstract);
  __PACKAGE__-&gt;virtual_methods(qw(new foo bar this that));
  package My::Private::Idaho;
  use base qw(My::Virtual::Idaho);
  sub new { ... }
  sub foo { ... }
  sub bar { ... }
  sub this { ... }
  # oops, forgot to implement that()!!  Whatever will happen?!
  # Meanwhile, in another piece of code!
  # KA-BLAM!  My::Private::Idaho fails to compile because it didn't
  # fully implement My::Virtual::Idaho.
  use My::Private::Idaho;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Class::Virtual provides <b>compile-time</b> enforcement. That means subclasses of your virtual class are <b>required</b> to implement all virtual methods or else it will not compile.</p> <h2>BUGS and CAVEATS</h2>
<p>Because this relies on <b>import()</b> it is important that your classes are <b>use</b>d instead of <b>require</b>d. This is a problem, and I'm trying to figure a way around it.</p>
<p>Also, if a subclass defines its own <b>import()</b> routine (I've done it) Class::Virtually::Abstract's compile-time checking is defeated.</p>
<p>Got to think of a better way to do this besides <b>import()</b>.</p> <h2>AUTHOR</h2>
<p>Original idea and code from Ben Tilly's AbstractClass http://www.perlmonks.org/index.pl?node_id=44300&amp;lastnode_id=45341</p>
<p>Embraced and Extended by Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Class::Virtual</p>
