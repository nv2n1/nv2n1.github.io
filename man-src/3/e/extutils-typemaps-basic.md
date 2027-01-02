---
title: "ExtUtils::Typemaps::Basic(3)"
name: "extutils-typemaps-basic"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-basic/"
description: "ExtUtils::Typemaps::Basic – A set of typemaps for simple types"
---

<p>ExtUtils::Typemaps::Basic – A set of typemaps for simple types</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::Basic;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get additional typemaps and merge them into mine
  $private_map-&gt;merge(typemap =&gt; ExtUtils::Typemaps::Basic-&gt;new);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::Basic&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a set of mappings for some basic integer, unsigned, and floating point types that aren't in perl's builtin typemap.</p> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::Basic&quot; object. It acts as any other &quot;ExtUtils::Typemaps&quot; object, except that it has the object maps initialized.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::Default</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
