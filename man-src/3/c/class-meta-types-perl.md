---
title: "Class::Meta::Types::Perl(3)"
name: "class-meta-types-perl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-meta-types-perl/"
description: "Class::Meta::Types::Perl – Perl data types"
---

<p>Class::Meta::Types::Perl – Perl data types</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Thingy;
  use strict;
  use Class::Meta;
  use Class::Meta::Types::Perl;
  # OR...
  # use Class::Meta::Types::Perl 'affordance';
  # OR...
  # use Class::Meta::Types::Perl 'semi-affordance';
  BEGIN {
      # Create a Class::Meta object for this class.
      my $cm = Class::Meta-&gt;new( key =&gt; 'thingy' );
      # Add an integer attribute.
      $cm-&gt;add_attribute( name =&gt; 'my_hash',
                          type =&gt; 'hash' );
      $cm-&gt;build;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Perl data types for use with Class::Meta attributes. Simply load it, then pass the name of one of its types to the add_attribute() method of a Class::Meta object. See Class::Meta::Type for more information on using and creating data types.</p>
<p>The validation checks for Class::Meta::Types::Perl are provided by the Class::Meta::Type's support for object type validation, since Perl data types are understood by UNIVERSAL::isa().</p>
<p>The data types created by Class::Meta::Types::Perl are:</p>
<dl> 
<dt>scalar</dt> 
<dd>A simple scalar value. This can be anything, and has no validation checks.</dd> 
<dt>scalarref</dt> 
<dd>A scalar reference. UNIVERSAL::isa() must return 'SCALAR'.</dd> 
<dt>array</dt> 
 
<dt>arrayref</dt> 
<dd>A array reference. UNIVERSAL::isa() must return 'ARRAY'.</dd> 
<dt>hash</dt> 
 
<dt>hashref</dt> 
<dd>A hash reference. UNIVERSAL::isa() must return 'HASH'.</dd> 
<dt>code</dt> 
 
<dt>coderef</dt> 
 
<dt>closure</dt> 
<dd>A code reference. Also known as a closure. UNIVERSAL::isa() must return 'CODE'.</dd>
</dl> <h2>SUPPORT</h2>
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
<dt>Class::Meta::Types::String</dt> 
 
<dt>Class::Meta::Types::Boolean</dt> 
 
<dt>Class::Meta::Types::Numeric</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
