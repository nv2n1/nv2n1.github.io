---
title: "Specio::Library::Builtins(3)"
name: "specio-library-builtins"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-library-builtins/"
description: "Specio::Library::Builtins – Implements type constraint objects for Perl's built-in types"
---

<p>Specio::Library::Builtins – Implements type constraint objects for Perl's built-in types</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>DESCRIPTION</h2>
<p>This library provides a set of types parallel to those provided by Moose.</p>
<p>The types are in the following hierarchy</p>

<pre>  Item
      Bool
      Maybe (of `a)
      Undef
      Defined
          Value
              Str
                  Num
                      Int
                  ClassName
          Ref
              ScalarRef (of `a)
              ArrayRef (of `a)
              HashRef (of `a)
              CodeRef
              RegexpRef
              GlobRef
              FileHandle
              Object
</pre> <h3>Item</h3>
<p>Accepts any value</p> <h3>Bool</h3>
<p>Accepts a non-reference that is &quot;undef&quot;, an empty string, 0, or 1. It also accepts any object which overloads boolification.</p> <h3>Maybe (of `a)</h3>
<p>A parameterizable type which accepts &quot;undef&quot; or the type &quot;`a&quot;. If not parameterized this type will accept any value.</p> <h3>Undef</h3>
<p>Only accepts &quot;undef&quot;.</p> <h3>Value</h3>
<p>Accepts any non-reference value.</p> <h3>Str</h3>
<p>Accepts any non-reference value or an object which overloads stringification.</p> <h3>Num</h3>
<p>Accepts nearly the same values as &quot;Scalar::Util::looks_like_number&quot;, but does not accept numbers with leading or trailing spaces, infinities, or NaN. Also accepts an object which overloads numification.</p> <h3>Int</h3>
<p>Accepts any integer value, or an object which overloads numification and numifies to an integer.</p> <h3>ClassName</h3>
<p>Accepts any value which passes &quot;Str&quot; where the string is a loaded package.</p> <h3>Ref</h3>
<p>Accepts any reference.</p> <h3>ScalarRef (of `a)</h3>
<p>Accepts a scalar reference or an object which overloads scalar dereferencing. If parameterized, the dereferenced value must be of type &quot;`a&quot;.</p> <h3>ArrayRef (of `a)</h3>
<p>Accepts a array reference or an object which overloads array dereferencing. If parameterized, the values in the arrayref must be of type &quot;`a&quot;.</p> <h3>HashRef (of `a)</h3>
<p>Accepts a hash reference or an object which overloads hash dereferencing. If parameterized, the values in the hashref must be of type &quot;`a&quot;.</p> <h3>CodeRef</h3>
<p>Accepts a code (sub) reference or an object which overloads code dereferencing.</p> <h3>RegexpRef</h3>
<p>Accepts a regex object created by &quot;qr//&quot; or an object which overloads regex interpolation.</p> <h3>GlobRef</h3>
<p>Accepts a glob reference or an object which overloads glob dereferencing.</p> <h3>FileHandle</h3>
<p>Accepts a glob reference which is an open file handle, any &quot;IO::Handle&quot; Object or subclass, or an object which overloads glob dereferencing and returns a glob reference which is an open file handle.</p> <h3>Object</h3>
<p>Accepts any blessed object.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
