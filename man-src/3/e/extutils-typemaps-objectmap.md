---
title: "ExtUtils::Typemaps::ObjectMap(3)"
name: "extutils-typemaps-objectmap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-objectmap/"
description: "ExtUtils::Typemaps::ObjectMap – A set of typemaps for opaque C/C++ objects"
---

<p>ExtUtils::Typemaps::ObjectMap – A set of typemaps for opaque C/C++ objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps::ObjectMap;
  # First, read my own type maps:
  my $private_map = ExtUtils::Typemaps-&gt;new(file =&gt; 'my.map');
  
  # Then, get the object map set and merge it into my maps
  $private_map-&gt;merge(typemap =&gt; ExtUtils::Typemaps::ObjectMap-&gt;new);
  
  # Now, write the combined map to an output file
  $private_map-&gt;write(file =&gt; 'typemap');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Typemaps::ObjectMap&quot; is an &quot;ExtUtils::Typemaps&quot; subclass that provides a set of mappings for using pointers to C/C++ objects as opaque objects from Perl.</p>
<p>These mappings are taken verbatim from Dean Roehrich's &quot;perlobject.map&quot;. They are:</p>

<pre>  # &quot;perlobject.map&quot;  Dean Roehrich, version 19960302
  #
  # TYPEMAPs
  #
  # HV *                -&gt; unblessed Perl HV object.
  # AV *                -&gt; unblessed Perl AV object.
  #
  # INPUT/OUTPUT maps
  #
  # O_*         -&gt; opaque blessed objects
  # T_*         -&gt; opaque blessed or unblessed objects
  #
  # O_OBJECT    -&gt; link an opaque C or C++ object to a blessed Perl object.
  # T_OBJECT    -&gt; link an opaque C or C++ object to an unblessed Perl object.
  # O_HvRV      -&gt; a blessed Perl HV object.
  # T_HvRV      -&gt; an unblessed Perl HV object.
  # O_AvRV      -&gt; a blessed Perl AV object.
  # T_AvRV      -&gt; an unblessed Perl AV object.
</pre> <h2>METHODS</h2>
<p>These are the overridden methods:</p> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::Typemaps::ObjectMap&quot; object. It acts as any other &quot;ExtUtils::Typemaps&quot; object, except that it has the object maps initialized.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps, ExtUtils::Typemaps::Default, ExtUtils::Typemaps::STL::String</p> <h2>AUTHOR</h2>
<p>The module was written by Steffen Mueller &lt;smueller@cpan.org&gt;, but the important bit, the typemap, was written by Dean Roehrich.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013 by Steffen Mueller</p>
<p>Except for the typemap code, which is copyright 1996 Dean Roehrich</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
