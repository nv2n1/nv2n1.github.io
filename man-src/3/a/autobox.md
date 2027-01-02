---
title: "autobox(3)"
name: "autobox"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autobox/"
description: "autobox – call methods on native types"
---

<p>autobox – call methods on native types</p> <h2>SYNOPSIS</h2>
<pre><code>    use autobox;
    # integers
        my $range = 10-&gt;to(1); # [ 10, 9, 8, 7, 6, 5, 4, 3, 2, 1 ]
    # floats
        my $error = 3.1415927-&gt;minus(22/7)-&gt;abs();
    # strings
        my @list = 'SELECT * FROM foo'-&gt;list();
        my $greeting = "Hello, world!"-&gt;upper(); # "HELLO, WORLD!"
        $greeting-&gt;for_each(\&amp;character_handler);
    # arrays and array refs
        my $schwartzian = @_-&gt;map(...)-&gt;sort(...)-&gt;map(...);
        my $hash = [ 'SELECT * FROM foo WHERE id IN (?, ?)', 1, 2 ]-&gt;hash();
    # hashes and hash refs
        { alpha =&gt; 'beta', gamma =&gt; 'vlissides' }-&gt;for_each(...);
        %hash-&gt;keys();
    # code refs
        my $plus_five = (\&amp;add)-&gt;curry()-&gt;(5);
        my $minus_three = sub { $_[0] - $_[1] }-&gt;reverse-&gt;curry-&gt;(3);
    # can, isa, VERSION, import and unimport can be accessed via autobox_class
        42-&gt;autobox_class-&gt;isa('MyNumber');
        say []-&gt;autobox_class-&gt;VERSION;</code></pre><h2>DESCRIPTION</h2>
<p>The autobox pragma allows methods to be called on integers, floats, strings, arrays, hashes, and code references in exactly the same manner as blessed references.</p>
<p>Autoboxing is transparent: values are not blessed into their (user-defined) implementation class (unless the method elects to bestow such a blessing) - they simply use its methods as though they are.</p>
<p>The classes (packages) into which the native types are boxed are fully configurable. By default, a method invoked on a non-object value is assumed to be defined in a class whose name corresponds to the ref() type of that value - or SCALAR if the value is a non-reference.</p>
<p>This mapping can be overridden by passing key/value pairs to the &quot;use autobox&quot; statement, in which the keys represent native types, and the values their associated classes.</p>
<p>As with regular objects, autoboxed values are passed as the first argument of the specified method. Consequently, given a vanilla &quot;use autobox&quot;:</p>

<pre>    &quot;Hello, world!&quot;-&gt;upper()
</pre>
<p>is invoked as:</p>

<pre>    SCALAR::upper(&quot;hello, world!&quot;)
</pre>
<p>while:</p>

<pre>    [ 1 .. 10 ]-&gt;for_each(sub { ... })
</pre>
<p>resolves to:</p>

<pre>    ARRAY::for_each([ 1 .. 10 ], sub { ... })
</pre>
<p>Values beginning with the array &quot;@&quot; and hash &quot;%&quot; sigils are passed by reference, i.e. under the default bindings:</p>

<pre>    @array-&gt;join(', ')
    @{ ... }-&gt;length()
    %hash-&gt;keys()
    %$hash-&gt;values()
</pre>
<p>are equivalent to:</p>

<pre>    ARRAY::join(\@array, ', ')
    ARRAY::length(\@{ ... })
    HASH::keys(\%hash)
    HASH::values(\%$hash)
</pre>
<p>Multiple &quot;use autobox&quot; statements can appear in the same scope. These are merged both &quot;horizontally&quot; (i.e. multiple classes can be associated with a particular type) and &quot;vertically&quot; (i.e. multiple classes can be associated with multiple types).</p>
<p>Thus:</p>

<pre>    use autobox SCALAR =&gt; 'Foo';
    use autobox SCALAR =&gt; 'Bar';
</pre>
<p>- associates SCALAR types with a synthetic class whose @ISA includes both Foo and Bar (in that order).</p>
<p>Likewise:</p>

<pre>    use autobox SCALAR =&gt; 'Foo';
    use autobox SCALAR =&gt; 'Bar';
    use autobox ARRAY  =&gt; 'Baz';
</pre>
<p>and</p>

<pre>    use autobox SCALAR =&gt; [ 'Foo', 'Bar' ];
    use autobox ARRAY  =&gt; 'Baz';
</pre>
<p>- bind SCALAR types to the Foo and Bar classes and ARRAY types to Baz.</p>
<p>autobox is lexically scoped, and bindings for an outer scope can be extended or countermanded in a nested scope:</p>

<pre>    {
        use autobox; # default bindings: autobox all native types
        ...
        {
            # appends 'MyScalar' to the @ISA associated with SCALAR types
            use autobox SCALAR =&gt; 'MyScalar';
            ...
        }
        # back to the default (no MyScalar)
        ...
    }
</pre>
<p>Autoboxing can be turned off entirely by using the &quot;no&quot; syntax:</p>

<pre>    {
        use autobox;
        ...
        no autobox;
        ...
    }
</pre>
<p>- or can be selectively disabled by passing arguments to the &quot;no autobox&quot; statement:</p>

<pre>    use autobox; # default bindings
    no autobox qw(SCALAR);
    []-&gt;foo(); # OK: ARRAY::foo([])
    &quot;Hello, world!&quot;-&gt;bar(); # runtime error
</pre>
<p>Autoboxing is not performed for barewords, i.e.</p>

<pre>    my $foo = Foo-&gt;new();
</pre>
<p>and:</p>

<pre>    my $foo = new Foo;
</pre>
<p>behave as expected.</p>
<p>Methods are called on native types by means of the arrow operator. As with regular objects, the right hand side of the operator can either be a bare method name or a variable containing a method name or subroutine reference. Thus the following are all valid:</p>

<pre>    sub method1 { ... }
    my $method2 = 'some_method';
    my $method3 = sub { ... };
    my $method4 = \&amp;some_method;
    &quot; ... &quot;-&gt;method1();
    [ ... ]-&gt;$method2();
    { ... }-&gt;$method3();
    sub { ... }-&gt;$method4();
</pre>
<p>A native type is only associated with a class if the type =&gt; class mapping is supplied in the &quot;use autobox&quot; statement. Thus the following will not work:</p>

<pre>    use autobox SCALAR =&gt; 'MyScalar';
    @array-&gt;some_array_method();
</pre>
<p>- as no class is specified for the ARRAY type. Note: the result of calling a method on a native type that is not associated with a class is the usual runtime error message:</p>

<pre>    Can't call method &quot;some_array_method&quot; on unblessed reference at ...
</pre>
<p>As a convenience, there is one exception to this rule. If &quot;use autobox&quot; is invoked with no arguments (ignoring the DEBUG option) the four main native types are associated with classes of the same name.</p>
<p>Thus:</p>

<pre>    use autobox;
</pre>
<p>- is equivalent to:</p>

<pre>    use autobox {
        SCALAR =&gt; 'SCALAR',
        ARRAY  =&gt; 'ARRAY',
        HASH   =&gt; 'HASH',
        CODE   =&gt; 'CODE',
    }
</pre>
<p>This facilitates one-liners and prototypes:</p>

<pre>    use autobox;
    sub SCALAR::split { [ split '', $_[0] ] }
    sub ARRAY::length { scalar @{$_[0]} }
    print &quot;Hello, world!&quot;-&gt;split-&gt;length();
</pre>
<p>However, using these default bindings is not recommended as there's no guarantee that another piece of code won't trample over the same namespace/methods.</p> <h2>OPTIONS</h2>
<p>A mapping from native types to their user-defined classes can be specified by passing a hashref or a list of key/value pairs to the &quot;use autobox&quot; statement.</p>
<p>The following example shows the range of valid arguments:</p>

<pre>    use autobox {
        SCALAR    =&gt; 'MyScalar'                     # class name
        ARRAY     =&gt; 'MyNamespace::',               # class prefix (ending in '::')
        HASH      =&gt; [ 'MyHash', 'MyNamespace::' ], # one or more class names and/or prefixes
        CODE      =&gt; ...,                           # any of the 3 value types above
        INTEGER   =&gt; ...,                           # any of the 3 value types above
        FLOAT     =&gt; ...,                           # any of the 3 value types above
        NUMBER    =&gt; ...,                           # any of the 3 value types above
        STRING    =&gt; ...,                           # any of the 3 value types above
        UNDEF     =&gt; ...,                           # any of the 3 value types above
        UNIVERSAL =&gt; ...,                           # any of the 3 value types above
        DEFAULT   =&gt; ...,                           # any of the 3 value types above
        DEBUG     =&gt; ...                            # boolean or coderef
    }
</pre>
<p>The INTEGER, FLOAT, NUMBER, STRING, SCALAR, ARRAY, HASH, CODE, UNDEF, DEFAULT and UNIVERSAL options can take three different types of value:</p>
<ul> <li>A class name, e.g.  <pre>    use autobox INTEGER =&gt; 'MyInt';
    </pre> <p>This binds the specified native type to the specified class. All methods invoked on values of type &quot;key&quot; will be dispatched as methods of the class specified in the corresponding &quot;value&quot;.</p> </li> <li>A namespace: this is a class prefix (up to and including the final '::') to which the specified type name (INTEGER, FLOAT, STRING etc.) will be appended: <p>Thus:</p>  <pre>    use autobox ARRAY =&gt; 'Prelude::';
    </pre> <p>is equivalent to:</p>  <pre>    use autobox ARRAY =&gt; 'Prelude::ARRAY';
    </pre> </li> <li>A reference to an array of class names and/or namespaces. This associates multiple classes with the specified type.</li>
</ul> <h3>DEFAULT</h3>
<p>The &quot;DEFAULT&quot; option specifies bindings for any of the four default types (SCALAR, ARRAY, HASH and CODE) not supplied in the &quot;use autobox&quot; statement. As with the other options, the &quot;value&quot; corresponding to the &quot;DEFAULT&quot; &quot;key&quot; can be a class name, a namespace, or a reference to an array containing one or more class names and/or namespaces.</p>
<p>Thus:</p>

<pre>    use autobox {
        STRING  =&gt; 'MyString',
        DEFAULT =&gt; 'MyDefault',
    }
</pre>
<p>is equivalent to:</p>

<pre>    use autobox {
        STRING  =&gt; 'MyString',
        SCALAR  =&gt; 'MyDefault',
        ARRAY   =&gt; 'MyDefault',
        HASH    =&gt; 'MyDefault',
        CODE    =&gt; 'MyDefault',
    }
</pre>
<p>Which in turn is equivalent to:</p>

<pre>    use autobox {
        INTEGER =&gt; 'MyDefault',
        FLOAT   =&gt; 'MyDefault',
        STRING  =&gt; [ 'MyString', 'MyDefault' ],
        ARRAY   =&gt; 'MyDefault',
        HASH    =&gt; 'MyDefault',
        CODE    =&gt; 'MyDefault',
    }
</pre>
<p>Namespaces in DEFAULT values have the default type name appended, which, in the case of defaulted SCALAR types, is SCALAR rather than INTEGER, FLOAT etc.</p>
<p>Thus:</p>

<pre>    use autobox {
        ARRAY   =&gt; 'MyArray',
        HASH    =&gt; 'MyHash',
        CODE    =&gt; 'MyCode',
        DEFAULT =&gt; 'MyNamespace::',
    }
</pre>
<p>is equivalent to:</p>

<pre>    use autobox {
        INTEGER =&gt; 'MyNamespace::SCALAR',
        FLOAT   =&gt; 'MyNamespace::SCALAR',
        STRING  =&gt; 'MyNamespace::SCALAR',
        ARRAY   =&gt; 'MyArray',
        HASH    =&gt; 'MyHash',
        CODE    =&gt; 'MyCode',
    }
</pre>
<p>Any of the four default types can be exempted from defaulting to the DEFAULT value by supplying a value of undef:</p>

<pre>    use autobox {
        HASH    =&gt; undef,
        DEFAULT =&gt; 'MyDefault',
    }
    42-&gt;foo # ok: MyDefault::foo
    []-&gt;bar # ok: MyDefault::bar
    %INC-&gt;baz # not ok: runtime error
</pre> <h3>UNDEF</h3>
<p>The pseudotype, UNDEF, can be used to autobox undefined values. These are not autoboxed by default.</p>
<p>This doesn't work:</p>

<pre>    use autobox;
    undef-&gt;foo(); # runtime error
</pre>
<p>This works:</p>

<pre>    use autobox UNDEF =&gt; 'MyUndef';
    undef-&gt;foo(); # ok
</pre>
<p>So does this:</p>

<pre>    use autobox UNDEF =&gt; 'MyNamespace::';
    undef-&gt;foo(); # ok
</pre> <h3>NUMBER, SCALAR and UNIVERSAL</h3>
<p>The virtual types NUMBER, SCALAR and UNIVERSAL function as macros or shortcuts which create bindings for their subtypes. The type hierarchy is as follows:</p>

<pre>  UNIVERSAL -+
             |
             +- SCALAR -+
             |          |
             |          +- NUMBER -+
             |          |          |
             |          |          +- INTEGER
             |          |          |
             |          |          +- FLOAT
             |          |
             |          +- STRING
             |
             +- ARRAY
             |
             +- HASH
             |
             +- CODE
</pre>
<p>Thus:</p>

<pre>    use autobox NUMBER =&gt; 'MyNumber';
</pre>
<p>is equivalent to:</p>

<pre>    use autobox {
        INTEGER =&gt; 'MyNumber',
        FLOAT   =&gt; 'MyNumber',
    }
</pre>
<p>And:</p>

<pre>    use autobox SCALAR =&gt; 'MyScalar';
</pre>
<p>is equivalent to:</p>

<pre>    use autobox {
        INTEGER =&gt; 'MyScalar',
        FLOAT   =&gt; 'MyScalar',
        STRING  =&gt; 'MyScalar',
    }
</pre>
<p>Virtual types can also be passed to &quot;unimport&quot; via the &quot;no autobox&quot; syntax. This disables autoboxing for the corresponding subtypes, e.g.</p>

<pre>    no autobox qw(NUMBER);
</pre>
<p>is equivalent to:</p>

<pre>    no autobox qw(INTEGER FLOAT);
</pre>
<p>Virtual type bindings can be mixed with ordinary bindings to provide fine-grained control over inheritance and delegation. For instance:</p>

<pre>    use autobox {
        INTEGER =&gt; 'MyInteger',
        NUMBER  =&gt; 'MyNumber',
        SCALAR  =&gt; 'MyScalar',
    }
</pre>
<p>would result in the following bindings:</p>

<pre>    42-&gt;foo              -&gt; [ MyInteger, MyNumber, MyScalar ]
    3.1415927-&gt;bar       -&gt; [ MyNumber, MyScalar ]
    &quot;Hello, world!&quot;-&gt;baz -&gt; [ MyScalar ]
</pre>
<p>Note that DEFAULT bindings take precedence over virtual type bindings, i.e.</p>

<pre>    use autobox {
        UNIVERSAL =&gt; 'MyUniversal',
        DEFAULT   =&gt; 'MyDefault', # default SCALAR, ARRAY, HASH and CODE before UNIVERSAL
    }
</pre>
<p>is equivalent to:</p>

<pre>  use autobox {
      INTEGER =&gt; [ 'MyDefault', 'MyUniversal' ],
      FLOAT   =&gt; [ 'MyDefault', 'MyUniversal' ], # ... etc.
  }
</pre> <h3>DEBUG</h3>
<p>&quot;DEBUG&quot; allows the autobox bindings for the current scope to be inspected, either by dumping them to the console or passing them to a callback function. This allows the computed bindings to be seen in &quot;longhand&quot;.</p>
<p>The option is ignored if the value corresponding to the &quot;DEBUG&quot; key is false.</p>
<p>If the value is a CODE ref, it is called with a reference to the hash containing the computed bindings for the current scope.</p>
<p>Finally, if &quot;DEBUG&quot; is true but not a CODE ref, the bindings are dumped to STDERR.</p>
<p>Thus:</p>

<pre>    use autobox DEBUG =&gt; 1, ...
</pre>
<p>or</p>

<pre>    use autobox DEBUG =&gt; sub { ... }, ...
</pre>
<p>or</p>

<pre>    sub my_callback ($) {
        my $hashref = shift;
        ...
    }
    use autobox DEBUG =&gt; \&amp;my_callback, ...
</pre> <h2>METHODS</h2> <h3>import</h3>
<p>This method sets up autobox bindings for the current lexical scope. It can be used to implement autobox extensions, i.e. lexically-scoped modules that provide autobox bindings for one or more native types without requiring calling code to &quot;use autobox&quot;.</p>
<p>This is done by subclassing autobox and overriding &quot;import&quot;. This allows extensions to effectively translate &quot;use MyModule&quot; into a bespoke &quot;use autobox&quot; call, e.g.:</p>

<pre>    package String::Trim;
    use base qw(autobox);
    sub import {
        my $class = shift;
        $class-&gt;SUPER::import(
            STRING =&gt; 'String::Trim::String'
        );
    }
    package String::Trim::String;
    sub trim {
        my $string = shift;
        $string =~ s/^\s+//;
        $string =~ s/\s+$//;
        $string;
    }
    1;
</pre>
<p>Note that &quot;trim&quot; is defined in an auxiliary class rather than in String::Trim itself to prevent String::Trim's own methods (i.e. the methods it inherits from autobox) being exposed to &quot;STRING&quot; types.</p>
<p>This module can now be used without a &quot;use autobox&quot; statement to enable the &quot;trim&quot; method in the current lexical scope, e.g.:</p>

<pre>    #!/usr/bin/env perl
    use String::Trim;
    print &quot;  Hello, world!  &quot;-&gt;trim();
</pre> <h2>UNIVERSAL METHODS FOR AUTOBOXED TYPES</h2> <h3>autobox_class</h3>
<p>autobox adds a single method to all autoboxed types: &quot;autobox_class&quot;. This can be used to call UNIVERSAL methods, i.e. &quot;can&quot;, &quot;DOES&quot;, &quot;import&quot;, &quot;isa&quot;, &quot;unimport&quot; and &quot;VERSION&quot;, e.g.</p>

<pre>    if (sub { ... }-&gt;autobox_class-&gt;can('curry')) ...
    if (42-&gt;autobox_class-&gt;isa('SCALAR')) ...
</pre>
<p>Note: &quot;autobox_class&quot; must <b>always</b> be used when calling these methods. Calling them directly on native types produces the same results as calling them with autobox disabled e.g.:</p>

<pre>    42-&gt;isa('NUMBER') # &quot;&quot; (interpreted as &quot;42&quot;-&gt;isa(&quot;NUMBER&quot;))
    []-&gt;can('push')   # Error: Can't call method &quot;can&quot; on unblessed reference
</pre> <h2>EXPORTS</h2> <h3>type</h3>
<p>autobox includes an additional module, autobox::universal, which exports a single subroutine, &quot;type&quot;.</p>
<p>This sub returns the type of its argument within autobox (which is essentially longhand for the type names used within perl). This value is used by autobox to associate a method invocant with its designated classes, e.g.</p>

<pre>    use autobox::universal qw(type);
    type(&quot;42&quot;)  # STRING
    type(42)    # INTEGER
    type(42.0)  # FLOAT
    type(undef) # UNDEF
</pre>
<p>autobox::universal is loaded automatically by autobox, and, as its name suggests, can be used to install a universal &quot;type&quot; method for autoboxed values, e.g.</p>

<pre>    use autobox UNIVERSAL =&gt; 'autobox::universal';
    42-&gt;type        # INTEGER
    3.1415927-&gt;type # FLOAT
    %ENV-&gt;type      # HASH
</pre> <h2>CAVEATS</h2> <h3>Performance</h3>
<p>Calling</p>

<pre>    &quot;Hello, world!&quot;-&gt;length()
</pre>
<p>is slightly slower than the equivalent method call on a string-like object, and significantly slower than</p>

<pre>    length(&quot;Hello, world!&quot;)
</pre> <h3>Gotchas</h3>
<p><i>Precedence</i></p>
<p>Due to Perl's precedence rules, some autoboxed literals may need to be parenthesized:</p>
<p>For instance, while this works:</p>

<pre>    my $curried = sub { ... }-&gt;curry();
</pre>
<p>this doesn't:</p>

<pre>    my $curried = \&amp;foo-&gt;curry();
</pre>
<p>The solution is to wrap the reference in parentheses:</p>

<pre>    my $curried = (\&amp;foo)-&gt;curry();
</pre>
<p>The same applies for signed integer and float literals:</p>

<pre>    # this works
    my $range = 10-&gt;to(1);
    # this doesn't work
    my $range = -10-&gt;to(10);
    # this works
    my $range = (-10)-&gt;to(10);
</pre>
<p><i>print BLOCK</i></p>
<p>Perl's special-casing for the &quot;print BLOCK ...&quot; syntax (see perlsub) means that &quot;print { expression() } ...&quot; (where the curly brackets denote an anonymous HASH ref) may require some further disambiguation:</p>

<pre>    # this works
    print { foo =&gt; 'bar' }-&gt;foo();
    # and this
    print { 'foo', 'bar' }-&gt;foo();
    # and even this
    print { 'foo', 'bar', @_ }-&gt;foo();
    # but this doesn't
    print { @_ }-&gt;foo() ? 1 : 0;
</pre>
<p>In the latter case, the solution is to supply something other than a HASH ref literal as the first argument to print():</p>

<pre>    # e.g.
    print STDOUT { @_ }-&gt;foo() ? 1 : 0;
    # or
    my $hashref = { @_ };
    print $hashref-&gt;foo() ? 1 : 0;
    # or
    print '', { @_ }-&gt;foo() ? 1 : 0;
    # or
    print '' . { @_ }-&gt;foo() ? 1 : 0;
    # or even
    { @_ }-&gt;print_if_foo(1, 0);
</pre>
<p><i>eval EXPR</i></p>
<p>Like most pragmas, autobox performs operations at compile time, and, as a result, runtime string &quot;eval&quot;s are not executed within its scope, i.e. this doesn't work:</p>

<pre>    use autobox;
    eval &quot;42-&gt;foo&quot;;
</pre>
<p>The workaround is to use autobox within the &quot;eval&quot;, e.g.</p>

<pre>    eval &lt;&lt;'EOS';
        use autobox;
        42-&gt;foo();
    EOS
</pre>
<p>Note that the &quot;eval BLOCK&quot; form works as expected:</p>

<pre>    use autobox;
    eval { 42-&gt;foo() }; # OK
</pre>
<p><i>Operator Overloading</i></p>
<p>Operator overloading via the overload pragma doesn't (automatically) work. autobox works by lexically overriding the arrow operator. It doesn't bless native types into objects, so overloading - or any other kind of &quot;magic&quot; which depends on values being blessed - doesn't apply.</p> <h2>VERSION</h2>
<p>3.0.2</p> <h2>SEE ALSO</h2>
<ul> <li>autobox::Core</li> <li>Moose::Autobox</li> <li>perl5i</li> <li>Scalar::Properties</li>
</ul> <h2>AUTHOR</h2>
<p>chocolateboy &lt;chocolate@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2003-2024 by chocolateboy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0 &lt;https://www.opensource.org/licenses/artistic-license-2.0.php&gt;.</p>
