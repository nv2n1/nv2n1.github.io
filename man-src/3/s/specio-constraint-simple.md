---
title: "Specio::Constraint::Simple(3)"
name: "specio-constraint-simple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-simple/"
description: "Specio::Constraint::Simple – Class for simple (non-parameterized or specialized) types"
---

<p>Specio::Constraint::Simple – Class for simple (non-parameterized or specialized) types</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $str = t('Str');
    print $str-&gt;name; # Str
    my $parent = $str-&gt;parent;
    if ( $str-&gt;value_is_valid($value) ) { ... }
    $str-&gt;validate_or_die($value);
    my $code = $str-&gt;inline_coercion_and_check('$_[0]');</code></pre><h2>DESCRIPTION</h2>
<p>This class implements simple type constraints, constraints without special properties or parameterization.</p>
<p>It does not actually contain any real code of its own. The entire implementation is provided by the Specio::Constraint::Role::Interface role, but the primary API for type constraints is documented here.</p>
<p>All other type constraint classes in this distribution implement this API, except where otherwise noted.</p> <h2>API</h2>
<p>This class provides the following methods.</p> <h3>Specio::Constraint::Simple-&gt;new(...)</h3>
<p>This creates a new constraint. It accepts the following named parameters:</p>
<ul> <li>name =&gt; $name <p>This is the type's name. The name is optional, but if provided it must be a string.</p> </li> <li>parent =&gt; $type <p>The type's parent type. This must be an object which does the Specio::Constraint::Role::Interface role.</p> <p>This parameter is optional.</p> </li> <li>constraint =&gt; sub { ... } <p>A subroutine reference implementing the constraint. It will be called as a method on the object and passed a single argument, the value to check.</p> <p>It should return true or false to indicate whether the value matches the constraint.</p> <p>This parameter is mutually exclusive with &quot;inline_generator&quot;.</p> <p>You can also pass this option with the key &quot;where&quot; in the parameter list.</p> </li> <li>inline_generator =&gt; sub { ... } <p>This should be a subroutine reference which returns a string containing a single term. This code should <i>not</i> end in a semicolon. This code should implement the constraint.</p> <p>The generator will be called as a method on the constraint with a single argument. That argument is the name of the variable being coerced, something like '$_[0]' or '$var'.</p> <p>The inline generator is expected to include code to implement both the current type and all its parents. Typically, the easiest way to do this is to write a subroutine something like this:</p>  <pre>  sub {
      my $self = shift;
      my $var  = shift;
      return $_[0]-&gt;parent-&gt;inline_check( $_[1] )
          . ' and more checking code goes here';
  }
    </pre> <p>This parameter is mutually exclusive with &quot;constraint&quot;.</p> <p>You can also pass this option with the key &quot;inline&quot; in the parameter list.</p> </li> <li>inline_environment =&gt; {} <p>This should be a hash reference of variable names (with sigils) and values for that variable. The values should be <i>references</i> to the values of the variables.</p> <p>This environment will be used when compiling the constraint as part of a subroutine. The named variables will be captured as closures in the generated subroutine, using Eval::Closure.</p> <p>It should be very rare to need to set this in the constructor. It's more likely that a special type subclass would need to provide values that it generates internally.</p> <p>If you do set this, you are responsible for generating variable names that won't clash with anything else in the inlined code.</p> <p>This parameter defaults to an empty hash reference.</p> </li> <li>message_generator =&gt; sub { ... } <p>A subroutine to generate an error message when the type check fails. The default message says something like &quot;Validation failed for type named Int declared in package Specio::Library::Builtins (.../Specio/blib/lib/Specio/Library/Builtins.pm) at line 147 in sub named (eval) with value 1.1&quot;.</p> <p>You can override this to provide something more specific about the way the type failed.</p> <p>The subroutine you provide will be called as a subroutine, <i>not as a method</i>, with two arguments. The first is the description of the type (the bit in the message above that starts with &quot;type named Int ...&quot; and ends with &quot;... in sub named (eval)&quot;. This description says what the thing is and where it was defined.</p> <p>The second argument is the value that failed the type check, after any coercions that might have been applied.</p> <p>You can also pass this option with the key &quot;message&quot; in the parameter list.</p> </li> <li>declared_at =&gt; $declared_at <p>This parameter must be a Specio::DeclaredAt object.</p> <p>This parameter is required.</p> </li>
</ul>
<p>It is possible to create a type without a constraint of its own.</p> <h3>$type-&gt;name</h3>
<p>Returns the name of the type as it was passed the constructor.</p> <h3>$type-&gt;parent</h3>
<p>Returns the parent type passed to the constructor. If the type has no parent this returns &quot;undef&quot;.</p> <h3>$type-&gt;is_anon</h3>
<p>Returns false for named types, true otherwise.</p> <h3>$type-&gt;is_a_type_of($other_type)</h3>
<p>Given a type object, this returns true if the type this method is called on is a descendant of that type or is that type.</p> <h3>$type-&gt;is_same_type_as($other_type)</h3>
<p>Given a type object, this returns true if the type this method is called on is the same as that type.</p> <h3>$type-&gt;coercions</h3>
<p>Returns a list of Specio::Coercion objects which belong to this constraint.</p> <h3>$type-&gt;coercion_from_type($name)</h3>
<p>Given a type name, this method returns a Specio::Coercion object which coerces from that type, if such a coercion exists.</p> <h3>$type-&gt;validate_or_die($value)</h3>
<p>This method does nothing if the value is valid. If it is not, it throws a Specio::Exception.</p> <h3>$type-&gt;value_is_valid($value)</h3>
<p>Returns true or false depending on whether the $value passes the type constraint.</p> <h3>$type-&gt;has_real_constraint</h3>
<p>This returns true if the type was created with a &quot;constraint&quot; or &quot;inline_generator&quot; parameter. This is used internally to skip type checks for types that don't actually implement a constraint.</p> <h3>$type-&gt;description</h3>
<p>This returns a string describing the type. This includes the type's name and where it was declared, so you end up with something like 'type named Foo declared in package My::Lib (lib/My/Lib.pm) at line 42'. If the type is anonymous the name will be &quot;anonymous type&quot;.</p> <h3>$type-&gt;id</h3>
<p>This is a unique id for the type as a string. This is useful if you need to make a hash key based on a type, for example. This should be treated as an essentially arbitrary and opaque string, and could change at any time in the future. If you want something human-readable, use the &quot;$type-&gt;description&quot; method.</p> <h3>$type-&gt;add_coercion($coercion)</h3>
<p>This adds a new Specio::Coercion to the type. If the type already has a coercion from the same type as the new coercion, it will throw an error.</p> <h3>$type-&gt;has_coercion_from_type($other_type)</h3>
<p>This method returns true if the type can coerce from the other type.</p> <h3>$type-&gt;coerce_value($value)</h3>
<p>This attempts to coerce a value into a new value that matches the type. It checks all of the type's coercions. If it finds one which has a &quot;from&quot; type that accepts the value, it runs the coercion and returns the new value.</p>
<p>If it cannot find a matching coercion it returns the original value.</p> <h3>$type-&gt;inline_coercion_and_check($var)</h3>
<p>Given a variable name, this returns a string of code and an environment hash that implements all of the type's coercions as well as the type check itself.</p>
<p>This will throw an exception unless both the type and all of its coercions are inlinable.</p>
<p>The generated code will throw a Specio::Exception if the type constraint fails. If the constraint passes, then the generated code returns the (possibly coerced) value.</p>
<p>The return value is a two-element list. The first element is the code. The second is a hash reference containing variables which need to be in scope for the code to work. This is intended to be passed to Eval::Closure's &quot;eval_closure&quot; subroutine.</p>
<p>The returned code is a single &quot;do { }&quot; block without a terminating semicolon.</p> <h3>$type-&gt;inline_assert($var)</h3>
<p>Given a variable name, this generates code that implements the constraint and throws an exception if the variable does not pass the constraint.</p>
<p>The return value is a two-element list. The first element is the code. The second is a hash reference containing variables which need to be in scope for the code to work. This is intended to be passed to Eval::Closure's &quot;eval_closure&quot; subroutine.</p> <h3>$type-&gt;inline_check($var)</h3>
<p>Given a variable name, this returns a string of code that implements the constraint. If the type is not inlinable, this method throws an error.</p> <h3>$type-&gt;inline_coercion($var)</h3>
<p>Given a variable name, this returns a string of code and an environment hash that implements all of the type's coercions. <i>It does not check that the</i> <i>resulting value is valid.</i></p>
<p>This will throw an exception unless all of the type's coercions are inlinable.</p>
<p>The return value is a two-element list. The first element is the code. The second is a hash reference containing variables which need to be in scope for the code to work. This is intended to be passed to Eval::Closure's &quot;eval_closure&quot; subroutine.</p>
<p>The returned code is a single &quot;do { }&quot; block without a terminating semicolon.</p> <h3>$type-&gt;<b>inline_environment()</b></h3>
<p>This returns a hash defining the variables that need to be closed over when inlining the type. The keys are full variable names like '$foo' or '@bar'. The values are <i>references</i> to a variable of the matching type.</p> <h3>$type-&gt;coercion_sub</h3>
<p>This method returns a sub ref that takes a single argument and applied all relevant coercions to it. This sub ref will use Sub::Quote if all the type's coercions are inlinable.</p>
<p>This method exists primarily for the benefit of Moo.</p> <h2>OVERLOADING</h2>
<p>All constraints implement the following overloads:</p> <h3>Subroutine De-referencing</h3>
<p>This is done for the benefit of Moo. The returned subroutine uses Sub::Quote if the type constraint is inlinable.</p> <h3>Stringification</h3>
<p>For non-anonymous types, this will be the type's name. For anonymous types, a string like &quot;__ANON__(Str)&quot; is generated. However, this string should not be expected to be stable across releases, so don't use it for things like equality checks!</p> <h3>Boolification</h3>
<p>This always returns true.</p> <h3>String Equality (eq)</h3>
<p>This calls &quot;$type-&gt;is_same_type_as($other)&quot; to compare the two types.</p> <h2>ROLES</h2>
<p>This role does the Specio::Constraint::Role::Interface and Specio::Role::Inlinable roles.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
