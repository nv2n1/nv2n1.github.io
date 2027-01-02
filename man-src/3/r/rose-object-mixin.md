---
title: "Rose::Object::MixIn(3)"
name: "rose-object-mixin"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-object-mixin/"
description: "Rose::Object::MixIn – A base class for mix-ins."
---

<p>Rose::Object::MixIn – A base class for mix-ins.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyMixInClass;
  use Rose::Object::MixIn(); # Use empty parentheses here
  our @ISA = qw(Rose::Object::MixIn);
  __PACKAGE__-&gt;export_tag(all =&gt; [ qw(my_cool_method my_other_method) ]);
  sub my_cool_method  { ... }
  sub my_other_method { ... }
  ...
  package MyClass;
  # Import methods my_cool_method() and my_other_method()
  use MyMixInClass qw(:all);
  ...
  package MyOtherClass;  
  # Import just my_cool_method()
  use MyMixInClass qw(my_cool_method);
  ...
  package YetAnotherClass;
  # Import just my_cool_method() as cool()
  use MyMixInClass { my_cool_method =&gt; 'cool' }</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Object::MixIn is a base class for mix-ins. A mix-in is a class that exports methods into another class. This export process is controlled with an Exporter-like interface, but Rose::Object::MixIn does not inherit from Exporter.</p>
<p>When you use a Rose::Object::MixIn-derived class, its import method is called at compile time. In other words, this:</p>

<pre>    use Rose::Object::MixIn 'a', 'b', { c =&gt; 'd' };
</pre>
<p>is the same thing as this:</p>

<pre>    BEGIN { Rose::Object::MixIn-&gt;import('a', 'b', { c =&gt; 'd' }) }
</pre>
<p>To prevent the import method from being run, put empty parentheses &quot;()&quot; after the package name instead of a list of arguments.</p>

<pre>    use Rose::Object::MixIn();
</pre>
<p>See the synopsis for an example of when this is handy: using Rose::Object::MixIn from within a subclass. Note that the empty parenthesis are important. The following is <i>not</i> equivalent:</p>

<pre>    # This is not the same thing as the example above!
    use Rose::Object::MixIn;
</pre>
<p>See the documentation for the import method below to learn what arguments it accepts.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>import ARGS</b></dt> 
<dd>Import the methods specified by ARGS into the package from which this method was called. If the current class can already perform one of these methods, a fatal error will occur. To override an existing method, you must use the &quot;-force&quot; argument (see below). <p>Valid formats for ARGS are as follows:</p> </dd>
</dl> <ul> <li><b>A method name</b> <p>Literal method names will be imported as-is.</p> </li> <li><b>A tag name</b> <p>Tags names are indicated with a leading colon. For example, &quot;:all&quot; specifies the &quot;all&quot; tag. A tag is a stand-in for a list of methods. See the export_tag method to learn how to create tags.</p> </li> <li><b>A reference to a hash</b> <p>Each key/value pair in this hash contains a method name and the name that it will be imported as. Use this feature to import methods under different names in order to avoid conflicts with existing methods.</p> </li> <li>&quot;-force&quot; <p>The special literal argument &quot;-force&quot; will cause the specified methods to be imported even if the calling class can already perform one or more of those methods.</p> </li> <li>&quot;-target_class CLASS&quot; <p>The special literal argument &quot;-target-class&quot; followed by a class name will cause the specified methods to be imported into CLASS rather than into the calling class.</p> </li>
</ul> <p>See the synopsis for several examples of the import method in action. (Remember, it's called implicitly when you use a Rose::Object::MixIn-derived class with anything other than an empty set of parenthesis &quot;()&quot; as an argument.)</p> <dl> 
<dt><b>clear_export_tags</b></dt> 
<dd>Delete the entire list of export tags.</dd> 
<dt><b>export_tag NAME [, ARRAYREF]</b></dt> 
<dd>Get or set the list of method names associated with a tag. The tag name should <i>not</i> begin with a colon. If ARRAYREF is passed, then the list of methods associated with the specific tag is set. <p>Returns a list (in list context) or a reference to an array (in scalar context) of method names. The array reference return value should be treated as read-only. If no such tag exists, and if an ARRAYREF is not passed, then a fatal error will occur.</p> </dd> 
<dt><b>export_tags</b></dt> 
<dd>Returns a list (in list context) and a reference to an array (in scalar context) containing the complete list of export tags. The array reference return value should be treated as read-only.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
