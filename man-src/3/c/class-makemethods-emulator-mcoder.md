---
title: "Class::MakeMethods::Emulator::mcoder(3)"
name: "class-makemethods-emulator-mcoder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-emulator-mcoder/"
description: "Class::MakeMethods::Emulator::mcoder – Emulate the mcoder module"
---

<p>Class::MakeMethods::Emulator::mcoder – Emulate the mcoder module</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MakeMethods::Emulator::mcoder 
           [qw(get set)] =&gt; [qw(color sound height)], 
           proxy =&gt; [qw(runner run walk stop)], 
           calculated =&gt; weight;
  sub _calculate_weight { shift-&gt;ask_weight }</code></pre><h2>DESCRIPTION</h2>
<p>This module emulates the functionality of the mcoder module, using Class::MakeMethods to generate similar methods.</p>
<p>For example, the following lines are equivalent:</p>

<pre>  use mcoder 'get' =&gt; 'foo';
  use mcoder::get 'foo';
  use Class::MakeMethods::Template::Hash 'scalar --get' =&gt; 'foo';
</pre>
<p>You may use this module directly, as shown in the SYNOPSIS above, or you may call &quot;use Class::MakeMethods::Emulator::mcoder '-take_namespace';&quot; to alias the mcoder namespace to this package, and subsequent calls to the original package will be transparently handled by this emulator. To remove the emulation aliasing, call &quot;use Class::MakeMethods::Emulator::mcoder '-release_namespace'&quot;. The same mechanism is also available for the &quot;sugar&quot; subclasses.</p>
<p><b>Caution:</b> This affects <b>all</b> subsequent uses of the mcoder module in your program, including those in other modules, and might cause unexpected effects.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Emulator for more about this family of subclasses.</p>
<p>See mcoder for documentation of the original module.</p>
