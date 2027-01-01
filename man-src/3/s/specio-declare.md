---
title: "Specio::Declare(3)"
name: "specio-declare"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-declare/"
description: "Specio::Declare – Specio declaration subroutines"
---

<p>Specio::Declare – Specio declaration subroutines</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Type::Library;
    use parent 'Specio::Exporter';
    use Specio::Declare;
    use Specio::Library::Builtins;
    declare(
        'Foo',
        parent =&gt; t('Str'),
        where  =&gt; sub { $_[0] =~ /foo/i },
    );
    declare(
        'ArrayRefOfInt',
        parent =&gt; t( 'ArrayRef', of =&gt; t('Int') ),
    );
    my $even = anon(
        parent =&gt; t('Int'),
        inline =&gt; sub {
            my $type      = shift;
            my $value_var = shift;
            return $value_var . ' % 2 == 0';
        },
    );
    coerce(
        t('ArrayRef'),
        from  =&gt; t('Foo'),
        using =&gt; sub { [ $_[0] ] },
    );
    coerce(
        $even,
        from  =&gt; t('Int'),
        using =&gt; sub { $_[0] % 2 ? $_[0] + 1 : $_[0] },
    );
    # Specio name is DateTime
    any_isa_type('DateTime');
    # Specio name is DateTimeObject
    object_isa_type( 'DateTimeObject', class =&gt; 'DateTime' );
    any_can_type(
        'Duck',
        methods =&gt; [ 'duck_walk', 'quack' ],
    );
    object_can_type(
        'DuckObject',
        methods =&gt; [ 'duck_walk', 'quack' ],
    );
    enum(
        'Colors',
        values =&gt; [qw( blue green red )],
    );
    intersection(
        'HashRefAndArrayRef',
        of =&gt; [ t('HashRef'), t('ArrayRef') ],
    );
    union(
        'IntOrArrayRef',
        of =&gt; [ t('Int'), t('ArrayRef') ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This package exports a set of type declaration helpers. Importing this package also causes it to create a &quot;t&quot; subroutine in the calling package.</p> <h2>SUBROUTINES</h2>
<p>This module exports the following subroutines.</p> <h3>t('name')</h3>
<p>This subroutine lets you access any types you have declared so far, as well as any types you imported from another type library.</p>
<p>If you pass an unknown name, it throws an exception.</p> <h3>declare(...)</h3>
<p>This subroutine declares a named type. The first argument is the type name, followed by a set of key/value parameters:</p>
<ul> <li>parent =&gt; $type <p>The parent should be another type object. Specifically, it can be anything which does the Specio::Constraint::Role::Interface role. The parent can be a named or anonymous type.</p> </li> <li>where =&gt; sub { ... } <p>This is a subroutine which defines the type constraint. It will be passed a single argument, the value to check, and it should return true or false to indicate whether or not the value is valid for the type.</p> <p>This parameter is mutually exclusive with the &quot;inline&quot; parameter.</p> </li> <li>inline =&gt; sub { ... } <p>This is a subroutine that is called to generate inline code to validate the type. Inlining can be <i>much</i> faster than simply providing a subroutine with the &quot;where&quot; parameter, but is often more complicated to get right.</p> <p>The inline generator is called as a method on the type with one argument. This argument is a <i>string</i> containing the variable name to use in the generated code. Typically this is something like '$_[0]' or '$value'.</p> <p>The inline generator subroutine should return a <i>string</i> of code representing a single term, and it <i>should not</i> be terminated with a semicolon. This allows the inlined code to be safely included in an &quot;if&quot; statement, for example. You can use &quot;do { }&quot; blocks and ternaries to get everything into one term. Do not assign to the variable you are testing. This single term should evaluate to true or false.</p> <p>The inline generator is expected to include code to implement both the current type and all its parents. Typically, the easiest way to do this is to write a subroutine something like this:</p>  <pre>  sub {
      my $self = shift;
      my $var  = shift;
      return $self-&gt;parent-&gt;inline_check($var)
          . ' and more checking code goes here';
  }
    </pre> <p>Or, more concisely:</p>  <pre>  sub { $_[0]-&gt;parent-&gt;inline_check( $_[1] ) . 'more code that checks $_[1]' }
    </pre> <p>The &quot;inline&quot; parameter is mutually exclusive with the &quot;where&quot; parameter.</p> </li> <li>message_generator =&gt; sub { ... } <p>A subroutine to generate an error message when the type check fails. The default message says something like &quot;Validation failed for type named Int declared in package Specio::Library::Builtins (.../Specio/blib/lib/Specio/Library/Builtins.pm) at line 147 in sub named (eval) with value 1.1&quot;.</p> <p>You can override this to provide something more specific about the way the type failed.</p> <p>The subroutine you provide will be called as a method on the type with two arguments. The first is the description of the type (the bit in the message above that starts with &quot;type named Int ...&quot; and ends with &quot;... in sub named (eval)&quot;. This description says what the thing is and where it was defined.</p> <p>The second argument is the value that failed the type check, after any coercions that might have been applied.</p> </li>
</ul> <h3>anon(...)</h3>
<p>This subroutine declares an anonymous type. It is identical to &quot;declare&quot; except that it expects a list of key/value parameters without a type name as the first parameter.</p> <h3>coerce(...)</h3>
<p>This declares a coercion from one type to another. The first argument should be an object which does the Specio::Constraint::Role::Interface role. This can be either a named or anonymous type. This type is the type that the coercion is <i>to</i>.</p>
<p>The remaining arguments are key/value parameters:</p>
<ul> <li>from =&gt; $type <p>This must be an object which does the Specio::Constraint::Role::Interface role. This is type that we are coercing <i>from</i>. Again, this can be either a named or anonymous type.</p> </li> <li>using =&gt; sub { ... } <p>This is a subroutine which defines the type coercion. It will be passed a single argument, the value to coerce. It should return a new value of the type this coercion is to.</p> <p>This parameter is mutually exclusive with the &quot;inline&quot; parameter.</p> </li> <li>inline =&gt; sub { ... } <p>This is a subroutine that is called to generate inline code to perform the coercion.</p> <p>The inline generator is called as a method on the type with one argument. This argument is a <i>string</i> containing the variable name to use in the generated code. Typically this is something like '$_[0]' or '$value'.</p> <p>The inline generator subroutine should return a <i>string</i> of code representing a single term, and it <i>should not</i> be terminated with a semicolon. This allows the inlined code to be safely included in an &quot;if&quot; statement, for example. You can use &quot;do { }&quot; blocks and ternaries to get everything into one term. This single term should evaluate to the new value.</p> </li>
</ul> <h2>DECLARATION HELPERS</h2>
<p>This module also exports some helper subs for declaring certain kinds of types:</p> <h3>any_isa_type, object_isa_type</h3>
<p>The &quot;any_isa_type&quot; helper creates a type which accepts a class name or object of the given class. The &quot;object_isa_type&quot; helper creates a type which only accepts an object of the given class.</p>
<p>These subroutines take a type name as the first argument. The remaining arguments are key/value pairs. Currently this is just the &quot;class&quot; key, which should be a class name. This is the class that the type requires.</p>
<p>The type name argument can be omitted to create an anonymous type.</p>
<p>You can also pass just a single argument, in which case that will be used as both the type's name and the class for the constraint to check.</p> <h3>any_does_type, object_does_type</h3>
<p>The &quot;any_does_type&quot; helper creates a type which accepts a class name or object which does the given role. The &quot;object_does_type&quot; helper creates a type which only accepts an object which does the given role.</p>
<p>These subroutines take a type name as the first argument. The remaining arguments are key/value pairs. Currently this is just the &quot;role&quot; key, which should be a role name. This is the class that the type requires.</p>
<p>This should just work (I hope) with roles created by Moose, Mouse, and Moo (using Role::Tiny).</p>
<p>The type name argument can be omitted to create an anonymous type.</p>
<p>You can also pass just a single argument, in which case that will be used as both the type's name and the role for the constraint to check.</p> <h3>any_can_type, object_can_type</h3>
<p>The &quot;any_can_type&quot; helper creates a type which accepts a class name or object with the given methods. The &quot;object_can_type&quot; helper creates a type which only accepts an object with the given methods.</p>
<p>These subroutines take a type name as the first argument. The remaining arguments are key/value pairs. Currently this is just the &quot;methods&quot; key, which can be either a string or array reference of strings. These strings are the required methods for the type.</p>
<p>The type name argument can be omitted to create an anonymous type.</p> <h3>enum</h3>
<p>This creates a type which accepts a string matching a given list of acceptable values.</p>
<p>The first argument is the type name. The remaining arguments are key/value pairs. Currently this is just the &quot;values&quot; key. This should an array reference of acceptable string values.</p>
<p>The type name argument can be omitted to create an anonymous type.</p> <h3>intersection</h3>
<p>This creates a type which is the intersection of two or more other types. A union only accepts values which match all of its underlying types.</p>
<p>The first argument is the type name. The remaining arguments are key/value pairs. Currently this is just the &quot;of&quot; key. This should an array reference of types.</p>
<p>The type name argument can be omitted to create an anonymous type.</p> <h3>union</h3>
<p>This creates a type which is the union of two or more other types. A union accepts any of its underlying types.</p>
<p>The first argument is the type name. The remaining arguments are key/value pairs. Currently this is just the &quot;of&quot; key. This should an array reference of types.</p>
<p>The type name argument can be omitted to create an anonymous type.</p> <h2>PARAMETERIZED TYPES</h2>
<p>You can create a parameterized type by calling &quot;t&quot; with additional parameters, like this:</p>

<pre>  my $arrayref_of_int = t( 'ArrayRef', of =&gt; t('Int') );
  my $arrayref_of_hashref_of_int = t(
      'ArrayRef',
      of =&gt; t(
          'HashRef',
          of =&gt; t('Int'),
      ),
  );
</pre>
<p>The &quot;t&quot; subroutine assumes that if it receives more than one argument, it should look up the named type and call &quot;$type-&gt;parameterize(...)&quot; with the additional arguments.</p>
<p>If the named type cannot be parameterized, it throws an error.</p>
<p>You can also call &quot;$type-&gt;parameterize&quot; directly if needed. See Specio::Constraint::Parameterizable for details.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
