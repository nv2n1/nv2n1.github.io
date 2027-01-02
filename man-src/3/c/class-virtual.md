---
title: "Class::Virtual(3)"
name: "class-virtual"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-virtual/"
description: "Class::Virtual – Base class for virtual base classes."
---

<p>Class::Virtual – Base class for virtual base classes.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Virtual::Idaho;
  use base qw(Class::Virtual);
  __PACKAGE__-&gt;virtual_methods(qw(new foo bar this that));
  package My::Private::Idaho;
  use base qw(My::Virtual::Idaho);
  # Check to make sure My::Private::Idaho implemented everything
  my @missing = __PACKAGE__-&gt;missing_methods;
  die __PACKAGE__ . ' forgot to implement ' . join ', ', @missing 
      if @missing;
  # If My::Private::Idaho forgot to implement new(), the program will
  # halt and yell about that.
  my $idaho = My::Private::Idaho-&gt;new;
  # See what methods we're obligated to implement.
  my @must_implement = __PACKAGE__-&gt;virtual_methods;</code></pre><h2>DESCRIPTION</h2>
<p><b>THIS MODULE IS DISCOURAGED!</b> Avoid using it for new code. There's nothing wrong with it, but there are better ways to accomplish the same thing. Look into the Moose ecosystem.</p>
<p>This is a base class for implementing virtual base classes (what some people call an abstract class). Kinda kooky. It allows you to explicitly declare what methods are virtual and that must be implemented by subclasses. This might seem silly, since your program will halt and catch fire when an unimplemented virtual method is hit anyway, but there's some benefits.</p>
<p>The error message is more informative. Instead of the usual &quot;Can't locate object method&quot; error, you'll get one explaining that a virtual method was left unimplemented.</p>
<p>Subclass authors can explicitly check to make sure they've implemented all the necessary virtual methods. When used as part of a regression test, it will shield against the virtual method requirements changing out from under the subclass.</p>
<p>Finally, subclass authors can get an explicit list of everything they're expected to implement.</p>
<p>Doesn't hurt and it doesn't slow you down.</p> <h3>Methods</h3>
<dl> 
<dt><b>virtual_methods</b></dt> 
<dd> <pre>  Virtual::Class-&gt;virtual_methods(@virtual_methods);
  my @must_implement = Sub::Class-&gt;virtual_methods;
    </pre> <p>This is an accessor to the list of virtual_methods. Virtual base classes will declare their list of virtual methods. Subclasses will look at them. Once the virtual methods are set they cannot be undone.</p> </dd> 
<dt><b>missing_methods</b></dt> 
<dd> <pre>  my @missing_methods = Sub::Class-&gt;missing_methods;
    </pre> <p>Returns a list of methods Sub::Class has not yet implemented.</p> </dd>
</dl> <h2>CAVEATS and BUGS</h2>
<p>Autoloaded methods are currently not recognized. I have no idea how to solve this.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>LEGAL</h2>
<p>Copyright 2000-2015 Michael G Schwern</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p> <h2>SEE ALSO</h2>
<p>Class::Virtually::Abstract</p>
