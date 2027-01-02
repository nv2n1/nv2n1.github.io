---
title: "Class::Adapter(3)"
name: "class-adapter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-adapter/"
description: "Class::Adapter – Perl implementation of the \"Adapter\" Design Pattern"
---

<p>Class::Adapter – Perl implementation of the &quot;Adapter&quot; Design Pattern</p> <h2>VERSION</h2>
<p>version 1.09</p> <h2>DESCRIPTION</h2>
<p>The &quot;Class::Adapter&quot; class is intended as an abstract base class for creating any sort of class or object that follows the <i>Adapter</i> pattern.</p> <h3>What is an Adapter?</h3>
<p>The term <i>Adapter</i> refers to a <i>&quot;Design Pattern&quot;</i> of the same name, from the famous <i>&quot;Gang of Four&quot;</i> book <i>&quot;Design Patterns&quot;</i>. Although their original implementation was designed for Java and similar single-inheritance strictly-typed language, the situation for which it applies is still valid.</p>
<p>An <i>Adapter</i> in this Perl sense of the term is when a class is created to achieve by composition (objects containing other object) something that can't be achieved by inheritance (sub-classing).</p>
<p>This is similar to the <i>Decorator</i> pattern, but is intended to be applied on a class-by-class basis, as opposed to being able to be applied one object at a time, as is the case with the <i>Decorator</i> pattern.</p>
<p>The &quot;Class::Adapter&quot; object holds a parent object that it &quot;wraps&quot;, and when a method is called on the &quot;Class::Adapter&quot;, it manually calls the same (or different) method with the same (or different) parameters on the parent object contained within it.</p>
<p>Instead of these custom methods being hooked in on an object-by-object basis, they are defined at the class level.</p>
<p>Basically, a &quot;Class::Adapter&quot; is one of your fall-back positions when Perl's inheritance model fails you, or is no longer good enough, and you need to do something twisty in order to make several APIs play nicely with each other.</p> <h3>What can I do with the actual Class::Adapter class</h3>
<p>Well... nothing really. It exist to provide some extremely low level fundamental methods, and to provide a common base for inheritance of Adapter classes.</p>
<p>The base &quot;Class::Adapter&quot; class doesn't even implement a way to push method calls through to the underlying object, since the way in which <b>that</b> happens is the bit that changes from case to case.</p>
<p>To actually DO something, you probably want to go take a look at Class::Adapter::Builder, which makes the creation of <i>Adapter</i> classes relatively quick and easy.</p> <h2>METHODS</h2>
<p>The &quot;Class::Adapter&quot; class itself supplies only the two most common methods, a default constructor and a private method to access the underlying object.</p> <h3>new $object</h3>
<p>The default &quot;new&quot; constructor takes a single object as argument and creates a new object which holds the passed object.</p>
<p>Returns a new &quot;Class::Adapter&quot; object, or &quot;undef&quot; if you do not pass in an object.</p> <h3>_OBJECT_</h3>
<p>The &quot;_OBJECT_&quot; method is provided primarily as a convenience, and a tool for people implementing sub-classes, and allows the &quot;Class::Adapter&quot; interface to provide a guaranteed correct way of getting to the underlying object, should you need to do so.</p> <h2>TO DO</h2>
<p>- Write more comprehensive tests</p> <h2>SEE ALSO</h2>
<p>Class::Adapter::Clear, Class::Adapter::Builder, Class::Decorator</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Class-Adapter&gt; (or bug-Class-Adapter@rt.cpan.org &lt;mailto:bug-Class-Adapter@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adam@ali.as&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
