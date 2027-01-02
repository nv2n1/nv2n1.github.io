---
title: "UR::Singleton(3)"
name: "ur-singleton"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-singleton/"
description: "UR::Singleton – Abstract class for implementing singleton objects"
---

<p>UR::Singleton – Abstract class for implementing singleton objects</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::SomeClass;
  use UR;
  class MyApp::SomeClass {
      is =&gt; 'UR::Singleton',
      has =&gt; [
          foo =&gt; { is =&gt; 'Number' },
      ]
  };
  $obj = MyApp::SomeClass-&gt;get();
  $obj-&gt;foo(1);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the infrastructure for singleton classes. Singletons are classes of which there can only be one instance, and that instance's ID is the class name.</p>
<p>If a class inherits from UR::Singleton, it overrides the default implementation of get() and is_loaded() in UR::Object with code that fabricates an appropriate object the first time it's needed.</p>
<p>Singletons are most often used as one of the parent classes for data sources within a Namespace. This makes it convienent to refer to them using only their name, as in a class definition.</p> <h2>METHODS</h2>
<dl> 
<dt>_singleton_object</dt> 
<dd> <pre>  $obj = Class::Name-&gt;_singleton_object;
  $obj = $obj-&gt;_singleton_object;
    </pre> <p>Returns the object instance whether it is called as a class or object method.</p> </dd> 
<dt>_singleton_class_name</dt> 
<dd> <pre>  $class_name = Class::Name-&gt;_singleton_class_name;
  $class_name = $obj-&gt;_singleton_class_name;
    </pre> <p>Returns the class name whether it is called as a class or object method.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object</p>
