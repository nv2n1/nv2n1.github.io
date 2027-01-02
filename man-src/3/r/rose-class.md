---
title: "Rose::Class(3)"
name: "rose-class"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-class/"
description: "Rose::Class – A very simple class base class."
---

<p>Rose::Class – A very simple class base class.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Rose::Class;
    our @ISA = qw(Rose::Class);
    sub foo { ... }
    ...
    MyClass-&gt;foo(...) or die MyClass-&gt;error;
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Class is a generic base class for classes. It provides a single class method (&quot;error&quot;), but may be expanded further in the future.</p>
<p>A class that inherits from Rose::Class is not expected to allow objects of that class to be instantiated, since the namespace for class and object methods is shared. For example, it is common for Rose::Object-derived classes to have &quot;error&quot; methods, but this would conflict with the Rose::Class method of the same name.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>error [ERROR]</b></dt> 
<dd>Get or set the class-wide error. By convention, this should be a scalar that stringifies to an error message. A simple scalar containing a string is the most commonly used value.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
