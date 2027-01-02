---
title: "Class::MakeMethods::Emulator::Inheritable(3)"
name: "class-makemethods-emulator-inheritable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-emulator-inheritable/"
description: "Class::MakeMethods::Emulator::Inheritable – Emulate Class::Inheritable"
---

<p>Class::MakeMethods::Emulator::Inheritable – Emulate Class::Inheritable</p> <h2>SYNOPSIS</h2>
<pre><code>  package Stuff;
  use base qw(Class::MakeMethods::Emulator::Inheritable);
  # Set up DataFile as inheritable class data.
  Stuff-&gt;mk_classdata('DataFile');
  # Declare the location of the data file for this class.
  Stuff-&gt;DataFile('/etc/stuff/data');</code></pre><h2>DESCRIPTION</h2>
<p>This module is an adaptor that provides emulatation of Class::Data::Inheritable by invoking similar functionality provided by Class::MakeMethods::ClassInherit.</p>
<p>The public interface provided by Class::MakeMethods::Emulator::Inheritable is identical to that of Class::Data::Inheritable.</p>
<p>Class::Data::Inheritable is for creating accessor/mutators to class data. That is, if you want to store something about your class as a whole (instead of about a single object). This data is then inherited by your subclasses and can be overridden.</p> <h2>USAGE</h2>
<p>As specified by Class::Data::Inheritable, clients should inherit from this module and then invoke the <b>mk_classdata()</b> method for each class method desired:</p>

<pre>  Class-&gt;mk_classdata($data_accessor_name);
</pre>
<p>This is a class method used to declare new class data accessors. A new accessor will be created in the Class using the name from $data_accessor_name.</p>

<pre>  Class-&gt;mk_classdata($data_accessor_name, $initial_value);
</pre>
<p>You may also pass a second argument to initialize the value.</p>
<p>To facilitate overriding, mk_classdata creates an alias to the accessor, <b>_field_accessor()</b>. So <b>Suitcase()</b> would have an alias <b>_Suitcase_accessor()</b> that does the exact same thing as <b>Suitcase()</b>. This is useful if you want to alter the behavior of a single accessor yet still get the benefits of inheritable class data. For example.</p>

<pre>  sub Suitcase {
      my($self) = shift;
      warn &quot;Fashion tragedy&quot; if @_ and $_[0] eq 'Plaid';
      $self-&gt;_Suitcase_accessor(@_);
  }
</pre> <h2>COMPATIBILITY</h2>
<p>Note that the internal implementation of Class::MakeMethods::ClassInherit does not match that of Class::Data::Inheritable. In particular, Class::Data::Inheritable installs new methods in subclasses when they first initialize their value, while</p> <h2>EXAMPLE</h2>
<p>The example provided by Class::Data::Inheritable is equally applicable to this emulator.</p>

<pre>  package Pere::Ubu;
  use base qw(Class::MakeMethods::Emulator::Inheritable);
  Pere::Ubu-&gt;mk_classdata('Suitcase');
</pre>
<p>will generate the method <b>Suitcase()</b> in the class Pere::Ubu.</p>
<p>This new method can be used to get and set a piece of class data.</p>

<pre>  Pere::Ubu-&gt;Suitcase('Red');
  $suitcase = Pere::Ubu-&gt;Suitcase;
</pre>
<p>The interesting part happens when a class inherits from Pere::Ubu:</p>

<pre>  package Raygun;
  use base qw(Pere::Ubu);
  
  # Raygun's suitcase is Red.
  $suitcase = Raygun-&gt;Suitcase;
</pre>
<p>Raygun inherits its Suitcase class data from Pere::Ubu.</p>
<p>Inheritance of class data works analgous to method inheritance. As long as Raygun does not &quot;override&quot; its inherited class data (by using <b>Suitcase()</b> to set a new value) it will continue to use whatever is set in Pere::Ubu and inherit further changes:</p>

<pre>  # Both Raygun's and Pere::Ubu's suitcases are now Blue
  Pere::Ubu-&gt;Suitcase('Blue');
</pre>
<p>However, should Raygun decide to set its own <b>Suitcase()</b> it has now &quot;overridden&quot; Pere::Ubu and is on its own, just like if it had overridden a method:</p>

<pre>  # Raygun has an orange suitcase, Pere::Ubu's is still Blue.
  Raygun-&gt;Suitcase('Orange');
</pre>
<p>Now that Raygun has overridden Pere::Ubu further changes by Pere::Ubu no longer effect Raygun.</p>

<pre>  # Raygun still has an orange suitcase, but Pere::Ubu is using Samsonite.
  Pere::Ubu-&gt;Suitcase('Samsonite');
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Emulator for more about this family of subclasses.</p>
<p>See Class::Data::Inheritable for documentation of the original module.</p>
<p>See perltootc for a discussion of class data in Perl.</p>
<p>See Class::MakeMethods::Standard::Inheritable and Class::MakeMethods::Template::ClassInherit for inheritable data methods.</p>
