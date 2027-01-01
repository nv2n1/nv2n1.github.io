---
title: "Class::Data::Accessor(3)"
name: "class-data-accessor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-data-accessor/"
description: "Class::Data::Accessor – Inheritable, overridable class and instance data accessor creation"
---

<p>Class::Data::Accessor – Inheritable, overridable class and instance data accessor creation</p> <h2>SYNOPSIS</h2>
<pre><code>  package Stuff;
  use base qw(Class::Data::Accessor);
  # Set up DataFile as inheritable class data.
  Stuff-&gt;mk_classaccessor('DataFile');
  # Declare the location of the data file for this class.
  Stuff-&gt;DataFile('/etc/stuff/data');
  # Or, all in one shot:
  Stuff-&gt;mk_classaccessor(DataFile =&gt; '/etc/stuff/data');
  Stuff-&gt;DataFile; # returns /etc/stuff/data
  my $stuff = Stuff-&gt;new; # your new, not ours
  $stuff-&gt;DataFile; # returns /etc/stuff/data
  $stuff-&gt;DataFile('/etc/morestuff'); # sets it on the object
  Stuff-&gt;DataFile; # still returns /etc/stuff/data</code></pre><h2>DESCRIPTION</h2>
<p><b>This module is now deprecated!</b></p>
<p>Please consider using Class::Accessor::Grouped or Moose</p>
<p>Class::Data::Accessor is the marriage of Class::Accessor and Class::Data::Inheritable into a single module. It is used for creating accessors to class data that overridable in subclasses as well as in class instances.</p>
<p>For example:</p>

<pre>  Pere::Ubu-&gt;mk_classaccessor('Suitcase');
</pre>
<p>will generate the method <b>Suitcase()</b> in the class Pere::Ubu.</p>
<p>This new method can be used to get and set a piece of class data.</p>

<pre>  Pere::Ubu-&gt;Suitcase('Red');
  $suitcase = Pere::Ubu-&gt;Suitcase;
</pre>
<p>Taking this one step further, you can make a subclass that inherits from Pere::Ubu:</p>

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
<p>Now that Raygun has overridden Pere::Ubu, further changes by Pere::Ubu no longer effect Raygun.</p>

<pre>  # Raygun still has an orange suitcase, but Pere::Ubu is using Samsonite.
  Pere::Ubu-&gt;Suitcase('Samsonite');
</pre>
<p>You can also override this class data on a per-object basis. If $obj isa Pere::Ubu then</p>

<pre>  $obj-&gt;Suitcase; # will return Samsonite
  $obj-&gt;Suitcase('Purple'); # will set Suitcase *for this object only*
</pre>
<p>And after you've done that,</p>

<pre>  $obj-&gt;Suitcase; # will return Purple
</pre>
<p>but</p>

<pre>  Pere::Ubu-&gt;Suitcase; # will still return Samsonite
</pre>
<p>If you don't want this behaviour use Class::Data::Inheritable instead.</p>
<p>&quot;mk_classaccessor&quot; will die if used as an object method instead of as a class method.</p> <h2>METHODS</h2> <h3>mk_classaccessor</h3>
<pre>  Class-&gt;mk_classaccessor($data_accessor_name);
  Class-&gt;mk_classaccessor($data_accessor_name =&gt; $value);
</pre>
<p>This is a class method used to declare new class data accessors. A new accessor will be created in the Class using the name from $data_accessor_name, and optionally initially setting it to the given value.</p>
<p>To facilitate overriding, mk_classaccessor creates an alias to the accessor, <b>_field_accessor()</b>. So <b>Suitcase()</b> would have an alias <b>_Suitcase_accessor()</b> that does the exact same thing as <b>Suitcase()</b>. This is useful if you want to alter the behavior of a single accessor yet still get the benefits of inheritable class data. For example.</p>

<pre>  sub Suitcase {
      my($self) = shift;
      warn &quot;Fashion tragedy&quot; if @_ and $_[0] eq 'Plaid';
      $self-&gt;_Suitcase_accessor(@_);
  }
</pre>
<p>Overriding accessors does not work in the same class as you declare the accessor in. It only works in subclasses due to the fact that subroutines are loaded at compile time and accessors are loaded at runtime, thus overriding any subroutines with the same name in the same class.</p> <h3>mk_classaccessors(@accessornames)</h3>
<p>Takes a list of names and generates an accessor for each name in the list using &quot;mk_classaccessor&quot;.</p> <h2>AUTHORS</h2>
<p>Based on the creative stylings of Damian Conway, Michael G Schwern, Tony Bowden (Class::Data::Inheritable) and Michael G Schwern, Marty Pauley (Class::Accessor).</p>
<p>Coded by Matt S Trout Tweaks by Christopher H. Laco.</p> <h2>BUGS and QUERIES</h2>
<p>If your object isn't hash-based, this will currently break. My modifications aren't exactly sophisticated so far.</p>
<p>mstrout@cpan.org or bug me on irc.perl.org, nick mst claco@cpan.org or irc.perl.org, nick claco</p> <h2>LICENSE</h2>
<p>This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself. (see http://dev.perl.org/licenses/artistic.html and http://www.opensource.org/licenses/gpl-license.php)</p> <h2>SEE ALSO</h2>
<p>perltootc has a very elaborate discussion of class data in Perl. Class::Accessor, Class::Data::Inheritable</p>
