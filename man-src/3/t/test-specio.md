---
title: "Test::Specio(3)"
name: "test-specio"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-specio/"
description: "Test::Specio – Test helpers for Specio"
---

<p>Test::Specio – Test helpers for Specio</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Specio qw( test_constraint :vars );
  test_constraint(
      t('Foo'), {
          accept =&gt; [ 'foo', 'bar' ],
          reject =&gt; [ 42,    {}, $EMPTY_STRING, $HASH_REF ],
      }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This package provides some helper functions and variables for testing Specio types.</p> <h2>EXPORTS</h2>
<p>This module provides the following exports:</p> <h3>test_constraint( $type, $tests, [ $describer ] )</h3>
<p>This subroutine accepts two arguments. The first should be a Specio type object. The second is hashref which can contain the keys &quot;accept&quot; and &quot;reject&quot;. Each key should contain an arrayref of values which the type accepts or rejects.</p>
<p>The third argument is optional. This is a sub reference which will be called to generate a description of the value being tested. This defaults to calling this package's &quot;describe&quot; sub, but you can provide your own.</p> <h3>describe($value)</h3>
<p>Given a value, this subroutine returns a string describing that value in a useful way for test output. It know about the various classes used for the variables exported by this package and will do something intelligent when such a variable.</p> <h3>builtins_tests( $GLOB, $GLOB_OVERLOAD, $GLOB_OVERLOAD_FH )</h3>
<p>This subroutine returns a hashref containing test variables for all builtin types. The hashref has a form like this:</p>

<pre>  {
      Bool =&gt; {
          accept =&gt; [
              $ZERO,
              $ONE,
              $BOOL_OVERLOAD_TRUE,
              $BOOL_OVERLOAD_FALSE,
              ...,
          ],
          reject =&gt; [
              $INT,
              $NEG_INT,
              $NUM,
              $NEG_NUM,
              ...,
              $OBJECT,
          ],
      },
      Maybe =&gt; {...},
  }
</pre>
<p>You need to pass in a glob, an object which overloads globification, and an object which overloads globification to return an open filehandle. See below for more details on how to create these things.</p> <h3><b>create_BAR_handle_code()</b></h3>
<p>Returns a string you can &quot;eval&quot; to create a bar filehandle named &quot;BAR&quot;. This should be used like this:</p>

<pre>  local *BAR;
  {
      local $@;
      eval create_BAR_handle_code();
      die $@ if $@;
  }
</pre> <h3>Variables</h3>
<p>This module also exports many variables containing values which are useful for testing constraints. Note that references are always empty unless stated otherwise. You can import these variables individually or import all of them with the &quot;:vars&quot; import tag.</p>
<ul> <li>$ZERO</li> <li>$ONE</li> <li>$INT <p>An arbitrary positive integer.</p> </li> <li>$NEG_INT <p>An arbitrary negative integer.</p> </li> <li>$NUM <p>An arbitrary positive non-integer number.</p> </li> <li>$NEG_NUM <p>An arbitrary negative non-integer number.</p> </li> <li>$EMPTY_STRING</li> <li>$STRING <p>An arbitrary non-empty string.</p> </li> <li>$NUM_IN_STRING <p>An arbitrary string which contains a number.</p> </li> <li>$INT_WITH_NL1 <p>An string containing an integer followed by a newline.</p> </li> <li>$INT_WITH_NL2 <p>An string containing a newline followed by an integer.</p> </li> <li>$SCALAR_REF</li> <li>$SCALAR_REF_REF <p>A reference containing a reference to a scalar.</p> </li> <li>$ARRAY_REF</li> <li>$HASH_REF</li> <li>$CODE_REF</li> <li>$GLOB_REF</li> <li>$FH <p>An opened filehandle.</p> </li> <li>$FH_OBJECT <p>An opened IO::File object.</p> </li> <li>$REGEX <p>A regex created with &quot;qr//&quot;.</p> </li> <li>$REGEX_OBJ <p>A regex created with &quot;qr//&quot; that was then blessed into class.</p> </li> <li>$FAKE_REGEX <p>A non-regex blessed into the &quot;Regexp&quot; class which Perl uses internally for &quot;qr//&quot; objects.</p> </li> <li>$OBJECT <p>An arbitrary object.</p> </li> <li>$UNDEF</li> <li>$CLASS_NAME <p>A string containing a loaded package name.</p> </li> <li>$BOOL_OVERLOAD_TRUE <p>An object which overloads boolification to return true.</p> </li> <li>$BOOL_OVERLOAD_FALSE <p>An object which overloads boolification to return false.</p> </li> <li>$STR_OVERLOAD_EMPTY <p>An object which overloads stringification to return an empty string.</p> </li> <li>$STR_OVERLOAD_FULL <p>An object which overloads stringification to return a non-empty string.</p> </li> <li>$STR_OVERLOAD_CLASS_NAME <p>An object which overloads stringification to return a loaded package name.</p> </li> <li>$NUM_OVERLOAD_ZERO</li> <li>$NUM_OVERLOAD_ONE</li> <li>$NUM_OVERLOAD_NEG</li> <li>$NUM_OVERLOAD_DECIMAL</li> <li>$NUM_OVERLOAD_NEG_DECIMAL</li> <li>$CODE_OVERLOAD</li> <li>$SCALAR_OVERLOAD <p>An object which overloads scalar dereferencing to return a non-empty string.</p> </li> <li>$ARRAY_OVERLOAD <p>An object which overloads array dereferencing to return a non-empty array.</p> </li> <li>$HASH_OVERLOAD <p>An object which overloads hash dereferencing to return a non-empty hash.</p> </li>
</ul> <h3>Globs and the _T::GlobOverload package</h3>
<p>To create a glob you can pass around for tests, use this code:</p>

<pre>  my $GLOB = do {
      no warnings 'once';
      *SOME_GLOB;
  };
</pre>
<p>The &quot;_T::GlobOverload&quot; package is defined when you load &quot;Test::Specio&quot; so you can create your own glob overloading objects. Such objects cannot be exported because the glob they return does not transfer across packages properly.</p>
<p>You can create such a variable like this:</p>

<pre>  local *FOO;
  my $GLOB_OVERLOAD = _T::GlobOverload-&gt;new( \*FOO );
</pre>
<p>If you want to create a glob overloading object that returns a filehandle, do this:</p>

<pre>  local *BAR;
  open BAR, '&lt;', $some_file or die $!;
  my $GLOB_OVERLOAD_FH = _T::GlobOverload-&gt;new( \*BAR );
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
