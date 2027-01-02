---
title: "Class::Meta::Types::String(3)"
name: "class-meta-types-string"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-meta-types-string/"
description: "Class::Meta::Types::String – String data types"
---

<p>Class::Meta::Types::String – String data types</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Thingy;
  use strict;
  use Class::Meta;
  use Class::Meta::Types::String;
  # OR...
  # use Class::Meta::Types::String 'affordance';
  # OR...
  # use Class::Meta::Types::String 'semi-affordance';
  BEGIN {
      # Create a Class::Meta object for this class.
      my $cm = Class::Meta-&gt;new( key =&gt; 'thingy' );
      # Add a string attribute.
      $cm-&gt;add_attribute( name =&gt; 'name',
                          type =&gt; 'string' );
      $cm-&gt;build;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a string data type for use with Class::Meta attributes. Simply load it, then pass &quot;string&quot; to the add_attribute() method of a Class::Meta object to create an attribute of the string data type. See Class::Meta::Type for more information on using and creating data types.</p> <h2>SUPPORT</h2>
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
 
<dt>Class::Meta::Types::Boolean</dt> 
 
<dt>Class::Meta::Types::Numeric</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
