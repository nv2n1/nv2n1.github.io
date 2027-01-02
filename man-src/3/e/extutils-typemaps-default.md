---
title: "ExtUtils::Typemaps::Default(3)"
name: "extutils-typemaps-default"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-default/"
description: "ExtUtils::Typemaps::Default – A set of useful typemaps"
---

<p>ExtUtils::Typemaps::Default – A set of useful typemaps</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::Default;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get the default set and merge it into my maps
  my $map = ExtUtils::Typemaps::Default-&gt;new;
  $private_map-&gt;merge(typemap =&gt; $map);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::Default&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a set of default mappings (in addition to what perl itself provides). These default mappings are currently defined as the combination of the mappings provided by the following typemap classes which are provided in this distribution:</p>
<p>ExtUtils::Typemaps::ObjectMap, ExtUtils::Typemaps::STL, ExtUtils::Typemaps::Basic</p> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::Default&quot; object.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::ObjectMap, ExtUtils::Typemaps::STL, ExtUtils::Typemaps::Basic</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
