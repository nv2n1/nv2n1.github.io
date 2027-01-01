---
title: "Class::Data::Inheritable(3)"
name: "class-data-inheritable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-data-inheritable/"
description: "Class::Data::Inheritable – Inheritable, overridable class data"
---

<p>Class::Data::Inheritable – Inheritable, overridable class data</p> <h2>SYNOPSIS</h2>
<pre><code>  package Stuff;
  use base qw(Class::Data::Inheritable);
  # Set up DataFile as inheritable class data.
  Stuff-&gt;mk_classdata('DataFile');
  # Declare the location of the data file for this class.
  Stuff-&gt;DataFile('/etc/stuff/data');
  # Or, all in one shot:
  Stuff-&gt;mk_classdata(DataFile =&gt; '/etc/stuff/data');</code></pre><h2>DESCRIPTION</h2>
<p>Class::Data::Inheritable is for creating accessor/mutators to class data. That is, if you want to store something about your class as a whole (instead of about a single object). This data is then inherited by your subclasses and can be overridden.</p>
<p>For example:</p>

<pre>  Pere::Ubu-&gt;mk_classdata('Suitcase');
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
<p>Inheritance of class data works analogous to method inheritance. As long as Raygun does not &quot;override&quot; its inherited class data (by using <b>Suitcase()</b> to set a new value) it will continue to use whatever is set in Pere::Ubu and inherit further changes:</p>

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
</pre> <h2>Methods</h2> <h3>mk_classdata</h3>
<pre>  Class-&gt;mk_classdata($data_accessor_name);
  Class-&gt;mk_classdata($data_accessor_name =&gt; $value);
</pre>
<p>This is a class method used to declare new class data accessors. A new accessor will be created in the Class using the name from $data_accessor_name, and optionally initially setting it to the given value.</p>
<p>To facilitate overriding, mk_classdata creates an alias to the accessor, <b>_field_accessor()</b>. So <b>Suitcase()</b> would have an alias <b>_Suitcase_accessor()</b> that does the exact same thing as <b>Suitcase()</b>. This is useful if you want to alter the behavior of a single accessor yet still get the benefits of inheritable class data. For example.</p>

<pre>  sub Suitcase {
      my($self) = shift;
      warn &quot;Fashion tragedy&quot; if @_ and $_[0] eq 'Plaid';
      $self-&gt;_Suitcase_accessor(@_);
  }
</pre> <h2>AUTHOR</h2>
<p>Original code by Damian Conway.</p>
<p>Maintained by Michael G Schwern until September 2005.</p>
<p>Now maintained by Tony Bowden.</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: <br/> bug-Class-Data-Inheritable@rt.cpan.org</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (c) 2000-2005, Damian Conway and Michael G Schwern. All Rights Reserved.</p>
<p>This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perltooc has a very elaborate discussion of class data in Perl.</p>
