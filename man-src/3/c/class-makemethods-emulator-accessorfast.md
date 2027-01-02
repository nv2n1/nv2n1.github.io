---
title: "Class::MakeMethods::Emulator::AccessorFast(3)"
name: "class-makemethods-emulator-accessorfast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-emulator-accessorfast/"
description: "Class::MakeMethods::Emulator::AccessorFast – Emulate Class::Accessor::Fast"
---

<p>Class::MakeMethods::Emulator::AccessorFast – Emulate Class::Accessor::Fast</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    
    use base qw(Class::MakeMethods::Emulator::AccessorFast);
    Foo-&gt;mk_accessors(qw(this that whatever));
    
    # Meanwhile, in a nearby piece of code!
    # Emulator::AccessorFast provides new().
    my $foo = Foo-&gt;new;
    
    my $whatever = $foo-&gt;whatever;    # gets $foo-&gt;{whatever}
    $foo-&gt;this('likmi');              # sets $foo-&gt;{this} = 'likmi'</code></pre><h2>DESCRIPTION</h2>
<p>This module emulates the functionality of Class::Accessor::Fast, using Class::MakeMethods to generate similar methods.</p>
<p>You may use it directly, as shown in the SYNOPSIS above,</p>
<p>Furthermore, you may call &quot;use Class::MakeMethods::Emulator::AccessorFast '-take_namespace';&quot; to alias the Class::Accessor::Fast namespace to this package, and subsequent calls to the original package will be transparently handled by this emulator. To remove the emulation aliasing, call &quot;use Class::MakeMethods::Emulator::AccessorFast '-release_namespace'&quot;.</p>
<p><b>Caution:</b> This affects <b>all</b> subsequent uses of Class::Accessor::Fast in your program, including those in other modules, and might cause unexpected effects.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Emulator for more about this family of subclasses.</p>
<p>See Class::Accessor::Fast for documentation of the original module.</p>
