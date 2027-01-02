---
title: "Class::MakeMethods::Utility::Inheritable(3)"
name: "class-makemethods-utility-inheritable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-utility-inheritable/"
description: "Class::MakeMethods::Utility::Inheritable – \"Inheritable\" data"
---

<p>Class::MakeMethods::Utility::Inheritable – &quot;Inheritable&quot; data</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  sub new { ... }
  
  package MySubclass;
  @ISA = 'MyClass';
  ...
  my $obj = MyClass-&gt;new(...);
  my $subobj = MySubclass-&gt;new(...);
  
  use Class::MakeMethods::Utility::Inheritable qw(get_vvalue set_vvalue );
  
  my $dataset = {};
  set_vvalue($dataset, 'MyClass', 'Foobar');    # Set value for class
  get_vvalue($dataset, 'MyClass');              # Gets value "Foobar"
  
  get_vvalue($dataset, $obj);                   # Objects "inherit"
  set_vvalue($dataset, $obj, 'Foible');         # Until you override
  get_vvalue($dataset, $obj);                   # Now finds "Foible"
  
  get_vvalue($dataset, 'MySubclass');           # Subclass "inherits"
  get_vvalue($dataset, $subobj);                # As do its objects
  set_vvalue($dataset, 'MySubclass', 'Foozle'); # Until we override it
  get_vvalue($dataset, 'MySubclass');           # Now finds "Foozle"
  
  get_vvalue($dataset, $subobj);                # Change cascades down
  set_vvalue($dataset, $subobj, 'Foolish');     # Until we override again
  
  get_vvalue($dataset, 'MyClass');              # Superclass is unchanged</code></pre><h2>DESCRIPTION</h2>
<p>This module provides several functions which allow you to store values in a hash corresponding to both objects and classes, and to retrieve those values by searching a object's inheritance tree until it finds a matching entry.</p>
<p>This functionality is used by Class::MakeMethods::Standard::Inheritable and Class::MakeMethods::Composite::Inheritable to construct methods that can both store class data and be overridden on a per-object level.</p> <h2>REFERENCE</h2> <h3>find_vself</h3>
<pre>  $vself = find_vself( $dataset, $instance );
</pre>
<p>Searches $instance's inheritance tree until it finds a matching entry in the dataset, and returns either the instance, the class that matched, or undef.</p> <h3>get_vvalue</h3>
<pre>  $value = get_vvalue( $dataset, $instance );
</pre>
<p>Searches $instance's inheritance tree until it finds a matching entry in the dataset, and returns that value</p> <h3>set_vvalue</h3>
<pre>  $value = set_vvalue( $dataset, $instance, $value );
</pre>
<p>Searches $instance's inheritance tree until it finds a matching entry in the dataset, and returns that value</p>
