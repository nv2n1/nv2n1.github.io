---
title: "Class::Meta::Types::Boolean(3)"
name: "class-meta-types-boolean"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-meta-types-boolean/"
description: "Class::Meta::Types::Boolean – Boolean data types"
---

<p>Class::Meta::Types::Boolean – Boolean data types</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Thingy;
  use strict;
  use Class::Meta;
  use Class::Meta::Types::Boolean;
  # OR...
  # use Class::Meta::Types::Boolean 'affordance';
  # OR...
  # use Class::Meta::Types::Boolean 'semi-affordance';
  BEGIN {
      # Create a Class::Meta object for this class.
      my $cm = Class::Meta-&gt;new( key =&gt; 'thingy' );
      # Add a boolean attribute.
      $cm-&gt;add_attribute( name =&gt; 'alive',
                          type =&gt; 'boolean' );
      $cm-&gt;build;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a boolean data type for use with Class::Meta attributes. Simply load it, then pass &quot;boolean&quot; (or the alias &quot;bool&quot;) to the add_attribute() method of a Class::Meta object to create an attribute of the boolean data type. See Class::Meta::Type for more information on using and creating data types.</p> <h3>Accessors</h3>
<p>Although the boolean data type has both &quot;default&quot; and &quot;affordance&quot; accessor options available, unlike the other data types that ship with Class::Meta, they have different implementations. The reason for this is to ensure that the value of a boolean attribute is always 0 or 1.</p>
<p>For the &quot;default&quot; accessor style, there is no difference in the interface from the default accessors for other data types. The default accessor merely checks the truth of the new value, and assigns 1 if it's a true value, and 0 if it's a false value. The result is an efficient accessor that maintains the consistency of the data.</p>
<p>For the &quot;affordance&quot; accessor style, however, the boolean data type varies in the accessors it creates. For example, for a boolean attributed named &quot;alive&quot;, instead of creating the &quot;get_alive&quot; and &quot;set_alive&quot; accessors common to other affordance-style accessors, it instead creates three:</p>
<dl> 
<dt>&quot;is_alive&quot;</dt> 
 
<dt>&quot;set_alive_on&quot;</dt> 
 
<dt>&quot;set_alive_off&quot;</dt> 

</dl>
<p>The result is highly efficient accessors that ensure the integrity of the data without the overhead of validation checks.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/class-meta/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/class-meta/issues/&gt; or by sending mail to bug-Class-Meta@rt.cpan.org &lt;mailto:bug-Class-Meta@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>Other classes of interest within the Class::Meta distribution include:</p>
<dl> 
<dt>Class::Meta</dt> 
<dd>This class contains most of the documentation you need to get started with Class::Meta.</dd> 
<dt>Class::Meta::Type</dt> 
<dd>This class manages the creation of data types.</dd> 
<dt>Class::Meta::Attribute</dt> 
<dd>This class manages Class::Meta class attributes, all of which are based on data types.</dd>
</dl>
<p>Other data type modules:</p>
<dl> 
<dt>Class::Meta::Types::Perl</dt> 
 
<dt>Class::Meta::Types::String</dt> 
 
<dt>Class::Meta::Types::Numeric</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
