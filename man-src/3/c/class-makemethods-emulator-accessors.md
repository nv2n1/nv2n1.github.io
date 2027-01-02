---
title: "Class::MakeMethods::Emulator::accessors(3)"
name: "class-makemethods-emulator-accessors"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-emulator-accessors/"
description: "Class::MakeMethods::Emulator::accessors – Emulate the accessors module"
---

<p>Class::MakeMethods::Emulator::accessors – Emulate the accessors module</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Class::MakeMethods::Emulator::accessors qw( foo bar baz );
  
  my $obj = bless {}, 'Foo';
  
  # generates chaining accessors:
  $obj-&gt;foo( 'hello ' )
      -&gt;bar( 'world' )
      -&gt;baz( "!\n" );
  
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz;</code></pre><p>This module also defines subpackages for the classic and chaining subclasses:</p><pre><code>  package Bar;
  use Class::MakeMethods::Emulator::accessors;
  use Class::MakeMethods::Emulator::accessors::classic qw( foo bar baz );
  my $obj = bless {}, 'Bar';
  # always return the current value, even on set:
  $obj-&gt;foo( 'hello ' ) if $obj-&gt;bar( 'world' );
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz( "!\n" );</code></pre><h2>DESCRIPTION</h2>
<p>This module emulates the functionality of the accessors module, using Class::MakeMethods to generate similar methods.</p>
<p>In particular, the following lines are equivalent:</p>

<pre>  use accessors 'foo';
  use Class::MakeMethods::Template::Hash 'scalar --get_set_chain' =&gt; 'foo';
  use accessors::chained 'foo';
  use Class::MakeMethods::Template::Hash 'scalar --get_set_chain' =&gt; 'foo';
  use accessors::classic 'foo';
  use Class::MakeMethods::Template::Hash 'scalar' =&gt; 'foo';
</pre>
<p>You may use this module directly, as shown in the SYNOPSIS above,</p>
<p>Furthermore, you may call &quot;use Class::MakeMethods::Emulator::accessors '-take_namespace';&quot; to alias the accessors namespace to this package, and subsequent calls to the original package will be transparently handled by this emulator. To remove the emulation aliasing, call &quot;use Class::MakeMethods::Emulator::accessors '-release_namespace'&quot;. The same mechanism is also available for the classic and chained subclasses.</p>
<p><b>Caution:</b> This affects <b>all</b> subsequent uses of the accessors module in your program, including those in other modules, and might cause unexpected effects.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Emulator for more about this family of subclasses.</p>
<p>See accessors for documentation of the original module.</p>
