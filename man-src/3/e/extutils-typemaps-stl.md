---
title: "ExtUtils::Typemaps::STL(3)"
name: "extutils-typemaps-stl"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-stl/"
description: "ExtUtils::Typemaps::STL – A set of useful typemaps for STL"
---

<p>ExtUtils::Typemaps::STL – A set of useful typemaps for STL</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::STL;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get the STL set and merge it into my maps
  my $map = ExtUtils::Typemaps::STL-&gt;new;
  $private_map-&gt;merge(typemap =&gt; $map);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::STL&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a few of default mappings for Standard Template Library types. These default mappings are currently defined as the combination of the mappings provided by the following typemap classes which are provided in this distribution:</p>
<p>ExtUtils::Typemaps::STL::Vector, ExtUtils::Typemaps::STL::String, ExtUtils::Typemaps::STL::List</p>
<p>More are to come, patches are welcome.</p> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::STL&quot; object.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::Default</p>
<p>ExtUtils::Typemaps::STL::String, ExtUtils::Typemaps::STL::Vector ExtUtils::Typemaps::STL::List</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
