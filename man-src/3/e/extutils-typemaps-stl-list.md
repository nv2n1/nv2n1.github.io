---
title: "ExtUtils::Typemaps::STL::List(3)"
name: "extutils-typemaps-stl-list"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-stl-list/"
description: "ExtUtils::Typemaps::STL::List – A set of typemaps for STL std::lists"
---

<p>ExtUtils::Typemaps::STL::List – A set of typemaps for STL std::lists</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::STL::List;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get the object map set and merge it into my maps
  $private_map-&gt;merge(typemap =&gt; ExtUtils::Typemaps::STL::List-&gt;new);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::STL::List&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a set of mappings for C++ STL lists. These are:</p>

<pre>  TYPEMAP
  std::list&lt;double&gt;             T_STD_LIST_DOUBLE
  std::list&lt;double&gt;*            T_STD_LIST_DOUBLE_PTR
  
  std::list&lt;int&gt;                T_STD_LIST_INT
  std::list&lt;int&gt;*               T_STD_LIST_INT_PTR
  
  std::list&lt;unsigned int&gt;       T_STD_LIST_UINT
  std::list&lt;unsigned int&gt;*      T_STD_LIST_UINT_PTR
  
  std::list&lt;std::string&gt;        T_STD_LIST_STD_STRING
  std::list&lt;std::string&gt;*       T_STD_LIST_STD_STRING_PTR
  
  std::list&lt;char*&gt;              T_STD_LIST_CSTRING
  std::list&lt;char*&gt;*             T_STD_LIST_CSTRING_PTR
</pre>
<p>All of these mean that the lists are converted to references to Perl arrays and vice versa.</p> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::STL::List&quot; object. It acts as any other &quot;ExtUtils::Typemaps&quot; object, except that it has the list type maps initialized.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::Default, ExtUtils::Typemaps::ObjectMap, ExtUtils::Typemaps::STL, ExtUtils::Typemaps::STL::String, ExtUtils::Typemaps::STL::Vector</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013 by Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
