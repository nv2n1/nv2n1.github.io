---
title: "Package::New(3)"
name: "package-new"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-new/"
description: "Package::New – Simple base package from which to inherit"
---

<p>Package::New – Simple base package from which to inherit</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Package;
  use base qw{Package::New}; #provides new and initialize</code></pre><h2>DESCRIPTION</h2>
<p>The Package::New object provides a consistent constructor for objects.</p>
<p>I find that I always need these two methods in every package that I build. I plan to use this package as the base for all of my CPAN packages.</p> <h2>RECOMMENDATIONS</h2> <h3>Sane defaults</h3>
<p>I recommend that you have sane default for all of your object properties. I recommend using code like this.</p>

<pre>  sub myproperty {
    my $self=shift;
    $self-&gt;{&quot;myproperty&quot;}=shift if @_;
    $self-&gt;{&quot;myproperty&quot;}=&quot;Default Value&quot; unless defined $self-&gt;{&quot;myproperty&quot;};
    return $self-&gt;{&quot;myproperty&quot;};
  }
</pre> <h3>use strict and warnings</h3>
<p>I recommend to always use strict, warnings and our version.</p>

<pre>  package My::Package;
  use base qw{Package::New};
  use strict;
  use warnings;
  our $VERSION='0.01';
</pre> <h3>Lazy Load where you can</h3>
<p>I recommend Lazy Loading where you can.</p>

<pre>  sub mymethod {
    my $self=shift;
    $self-&gt;load unless $self-&gt;loaded;
    return $self-&gt;{&quot;mymethod&quot;};
  }
</pre>  <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $obj = Package::New-&gt;new(key=&gt;$value, ...);
</pre> <h3>initialize</h3>
<p>You can override this method in your package if you need to do something after construction. But, lazy loading may be a better option.</p> <h2>BUGS</h2>
<p>Log on RT and contact the author.</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com provides support services for all Perl applications including this package.</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  DavisNetworks.com
  http://www.DavisNetworks.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2> <h3>Building Blocks</h3>
<p>base, parent</p> <h3>Other Light Weight Base Objects Similar to Package::New</h3>
<p>Package::Base, Class::Base, Class::Easy, Object::Tiny, Badger::Base</p> <h3>Heavy Base Objects - Drink the Kool-Aid</h3>
<p>VSO, Class::Accessor::Fast, Class::Accessor, Moose, (as well as Moose-alikes Moo, Mouse), Class::MethodMaker, Class::Meta</p> <h3>Even more</h3>
<p>Spiffy, mixin, SUPER, Class::Trait, Class::C3, Moose::Role</p>
