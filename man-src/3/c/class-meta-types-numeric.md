---
title: "Class::Meta::Types::Numeric(3)"
name: "class-meta-types-numeric"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-meta-types-numeric/"
description: "Class::Meta::Types::Numeric – Numeric data types"
---

<p>Class::Meta::Types::Numeric – Numeric data types</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Thingy;
  use strict;
  use Class::Meta;
  use Class::Meta::Types::Numeric;
  # OR...
  # use Class::Meta::Types::Numeric 'affordance';
  # OR...
  # use Class::Meta::Types::Numeric 'semi-affordance';
  BEGIN {
      # Create a Class::Meta object for this class.
      my $cm = Class::Meta-&gt;new( key =&gt; 'thingy' );
      # Add an integer attribute.
      $cm-&gt;add_attribute( name =&gt; 'age',
                          type =&gt; 'integer' );
      $cm-&gt;build;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides numeric data types for use with Class::Meta attributes. Simply load it, then pass the name of one of its types to the add_attribute() method of a Class::Meta object to create attributes of the numeric data type. See Class::Meta::Type for more information on using and creating data types.</p>
<p>The validation checks for Class::Meta::Types::Numeric are provided by the Data::Types module. Consult its documentation to find out what it considers to be a number and what's not.</p>
<p>The data types created by Class::Meta::Types::Numeric are:</p>
<dl> 
<dt>whole</dt> 
<dd>A whole number. That is, a positive integer.</dd> 
<dt>integer</dt> 
 
<dt>int</dt> 
<dd>An integer number.</dd> 
<dt>decimal</dt> 
 
<dt>dec</dt> 
<dd>A decimal number.</dd> 
<dt>real</dt> 
<dd>A real number.</dd> 
<dt>float</dt> 
<dd>A floating point number.</dd>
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
<dt>Class::Meta::Types::Perl</dt> 
 
<dt>Class::Meta::Types::String</dt> 
 
<dt>Class::Meta::Types::Boolean</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
