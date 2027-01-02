---
title: "Class::MakeMethods::Emulator::Singleton(3)"
name: "class-makemethods-emulator-singleton"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-emulator-singleton/"
description: "Class::MakeMethods::Emulator::Singleton – Emulate Class::Singleton"
---

<p>Class::MakeMethods::Emulator::Singleton – Emulate Class::Singleton</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MakeMethods::Emulator::Singleton; 
  
  # returns a new instance
  my $one = Class::MakeMethods::Emulator::Singleton-&gt;instance();
  # returns same instance
  my $two = Class::MakeMethods::Emulator::Singleton-&gt;instance();</code></pre><h2>COMPATIBILITY</h2>
<p>This module emulates the functionality of Class::Singleton, using Class::MakeMethods to generate similar methods.</p>
<p>You may use it directly, as shown in the SYNOPSIS above,</p>
<p>Furthermore, you may call &quot;use Class::MakeMethods::Emulator::Singleton '-take_namespace';&quot; to alias the Class::Singleton namespace to this package, and subsequent calls to the original package will be transparently handled by this emulator. To remove the emulation aliasing, call &quot;use Class::MakeMethods::Emulator::Singleton '-release_namespace'&quot;.</p>
<p><b>Caution:</b> This affects <b>all</b> subsequent uses of Class::Singleton in your program, including those in other modules, and might cause unexpected effects.</p> <h2>DESCRIPTION</h2>
<p>A Singleton describes an object class that can have only one instance in any system. An example of a Singleton might be a print spooler or system registry. This module implements a Singleton class from which other classes can be derived. By itself, the Class::Singleton module does very little other than manage the instantiation of a single object. In deriving a class from Class::Singleton, your module will inherit the Singleton instantiation method and can implement whatever specific functionality is required.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Emulator for more about this family of subclasses.</p>
<p>See Class::Singleton for documentation of the original module.</p>
<p>For a description and discussion of the Singleton class, see &quot;Design Patterns&quot;, Gamma et al, Addison-Wesley, 1995, ISBN 0-201-63361-2.</p>
<p>See &quot;new&quot; in Class::MakeMethods::Hash and &quot;instance&quot; in Class::MakeMethods::ClassVar for documentation of the created methods.</p>
