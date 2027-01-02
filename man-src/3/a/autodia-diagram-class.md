---
title: "Autodia::Diagram::Class(3)"
name: "autodia-diagram-class"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-diagram-class/"
description: "Autodia::Diagram::Class – Class that holds, updates and outputs the values of a diagram element of type class."
---

<p>Autodia::Diagram::Class – Class that holds, updates and outputs the values of a diagram element of type class.</p> <h2>SYNOPSIS</h2>
<pre><code>use Autodia::Diagram::Class;
my $Class = Autodia::Diagram::Class-&gt;new;</code></pre><h3>Description</h3><p>Autodia::Diagram::Class is an object that represents the Dia UML Class element within a Dia diagram. It holds, outputs and allows the addition of attributes, relationships and methods.</p><h2>METHODS</h2> <h3>Constructor</h3>
<p>my $Class = Autodia::Diagram::Class-&gt;new($name);</p>
<p>creates and returns a simple Autodia::Diagram::Class object, containing its name and its original position (default 0,0).</p> <h3>Accessors</h3>
<p>Autodia::Diagram::Class attributes are accessed through methods, rather than directly. Each attribute is available through calling the method of its name, ie <b>Inheritances()</b>. The methods available are :</p>
<p>Operations, Attributes, Inheritances, Dependencies, Parent, and has_child. The first 4 return a list, the later return a string.</p>
<p>Adding elements to the Autodia::Diagram::Class is achieved through the add_&lt;attribute&gt; methods, ie <b>add_inheritance()</b>.</p>
<p>Rather than remove an element from the diagram it is marked as redundant and replaced with a superseding element, as Autodia::Diagram::Class has highest precedence it won't be superseded and so doesn't have a <b>redundant()</b> method. Superclass and Component do.</p> <h3>Accessing and manipulating the Autodia::Diagram::Class</h3>
<p>$Class-&gt;<b>Attributes()</b>, <b>Inheritances()</b>, <b>Operations()</b>, and <b>Dependencies()</b> all return a list of their respective elements.</p>
<p>$Class-&gt;<b>Parent()</b>, and <b>has_child()</b> return the value of the parent or child respectively if present otherwise a false.</p>
<p>$Class-&gt;<b>add_attribute()</b>, <b>add_inheritance()</b>, <b>add_operation()</b>, and <b>add_dependancy()</b> all add a new element of their respective types.</p> <h3>See Also</h3>
<p>Autodia::DiagramObject</p>
<p>Autodia::Diagram</p>
<p>Autodia::DiagramSuperclass</p>
<p>Autodia::DiagramInheritance</p> <h2>AUTHOR</h2>
<p>Aaron Trevena, &lt;aaron.trevena@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 by Aaron Trevena</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
