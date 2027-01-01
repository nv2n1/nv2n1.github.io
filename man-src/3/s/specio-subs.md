---
title: "Specio::Subs(3)"
name: "specio-subs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-subs/"
description: "Specio::Subs – Make validation and coercion subs from Specio types"
---

<p>Specio::Subs – Make validation and coercion subs from Specio types</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  use Specio::Subs qw( Specio::Library::Builtins Specio::Library::Perl My::Lib );
  if ( is_PackageName($var) ) { ... }
  assert_Str($var);
  my $person1 = to_Person($var);
  my $person2 = force_Person($var);</code></pre><h2>DESCRIPTION</h2>
<p>This module generates a set of helpful validation and coercion subroutines for all of the types defined in one or more libraries.</p>
<p>To use it, simply import &quot;Specio::Subs&quot; passing a list of one or more library names. This module will load those libraries as needed.</p>
<p>If any of the types in any libraries have names that do not work as part of a Perl subroutine name, this module will throw an exception.</p>
<p>If you have Sub::Util or Sub::Name installed, one of those will be used to name the generated subroutines.</p> <h2>&quot;EXPORTS&quot;</h2>
<p>The following subs are created in the importing package:</p> <h3>is_$type($value)</h3>
<p>This subroutine returns a boolean indicating whether or not the $value is valid for the type.</p> <h3>assert_$type($value)</h3>
<p>This subroutine dies if the $value is not valid for the type.</p> <h3>to_$type($value)</h3>
<p>This subroutine attempts to coerce $value into the given type. If it cannot be coerced it returns the original $value.</p>
<p>This is only created if the type has coercions.</p> <h3>force_$type($value)</h3>
<p>This subroutine attempts to coerce $value into the given type, and dies if it cannot do so.</p>
<p>This is only created if the type has coercions.</p> <h2>ADDITIONAL API</h2>
<p>This module has a subroutine named &quot;subs_installed_into&quot;. It is not exported but it can be called by its fully qualified name. It accepts a single argument, a package name. It returns a list of subs that it generated and installed in the given package, if any.</p>
<p>This exists to make it easy to write a type library that combines other libraries and generates helper subs for export all at once.</p>
<p>See the Specio::Exporter docs for more details.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
