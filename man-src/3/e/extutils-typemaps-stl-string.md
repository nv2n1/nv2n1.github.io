---
title: "ExtUtils::Typemaps::STL::String(3)"
name: "extutils-typemaps-stl-string"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-stl-string/"
description: "ExtUtils::Typemaps::STL::String – A set of typemaps for STL std::strings"
---

<p>ExtUtils::Typemaps::STL::String – A set of typemaps for STL std::strings</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::STL::String;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get the object map set and merge it into my maps
  $private_map-&gt;merge(typemap =&gt; ExtUtils::Typemaps::STL::String-&gt;new);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::STL::String&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a set of mappings for C++ STL strings. These are:</p>

<pre>  TYPEMAP
  std::string   T_STD_STRING
  std::string*  T_STD_STRING_PTR
  INPUT
  T_STD_STRING
      $var = std::string( SvPV_nolen( $arg ), SvCUR( $arg ) );
  T_STD_STRING_PTR
      $var = new std::string( SvPV_nolen( $arg ), SvCUR( $arg ) );
  OUTPUT
  T_STD_STRING
      $arg = newSVpvn( $var.c_str(), $var.length() );
  T_STD_STRING_PTR
      $arg = newSVpvn( $var-&gt;c_str(), $var-&gt;length() );
</pre> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::STL::String&quot; object. It acts as any other &quot;ExtUtils::Typemaps&quot; object, except that it has the string type maps initialized.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::Default, ExtUtils::Typemaps::ObjectMap</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
