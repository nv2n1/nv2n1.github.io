---
title: "ExtUtils::Typemaps::STL::Vector(3)"
name: "extutils-typemaps-stl-vector"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-stl-vector/"
description: "ExtUtils::Typemaps::STL::Vector – A set of typemaps for STL std::vectors"
---

<p>ExtUtils::Typemaps::STL::Vector – A set of typemaps for STL std::vectors</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::STL::Vector;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get the object map set and merge it into my maps
  $private_map-&gt;merge(typemap =&gt; ExtUtils::Typemaps::STL::Vector-&gt;new);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::STL::Vector&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a set of mappings for C++ STL vectors. These are:</p>

<pre>  TYPEMAP
  std::vector&lt;double&gt;           T_STD_VECTOR_DOUBLE
  std::vector&lt;double&gt;*          T_STD_VECTOR_DOUBLE_PTR
  
  std::vector&lt;int&gt;              T_STD_VECTOR_INT
  std::vector&lt;int&gt;*             T_STD_VECTOR_INT_PTR
  
  std::vector&lt;unsigned int&gt;     T_STD_VECTOR_UINT
  std::vector&lt;unsigned int&gt;*    T_STD_VECTOR_UINT_PTR
  
  std::vector&lt;std::string&gt;      T_STD_VECTOR_STD_STRING
  std::vector&lt;std::string&gt;*     T_STD_VECTOR_STD_STRING_PTR
  
  std::vector&lt;char*&gt;    T_STD_VECTOR_CSTRING
  std::vector&lt;char*&gt;*   T_STD_VECTOR_CSTRING_PTR
</pre>
<p>All of these mean that the vectors are converted to references to Perl arrays and vice versa.</p> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::STL::Vector&quot; object. It acts as any other &quot;ExtUtils::Typemaps&quot; object, except that it has the vector type maps initialized.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::Default, ExtUtils::Typemaps::ObjectMap, ExtUtils::Typemaps::STL, ExtUtils::Typemaps::STL::String</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
