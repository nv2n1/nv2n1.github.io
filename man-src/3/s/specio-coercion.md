---
title: "Specio::Coercion(3)"
name: "specio-coercion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-coercion/"
description: "Specio::Coercion – A class representing a coercion from one type to another"
---

<p>Specio::Coercion – A class representing a coercion from one type to another</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $coercion = $type-&gt;coercion_from_type('Int');
    my $new_value = $coercion-&gt;coerce_value(42);
    if ( $coercion-&gt;can_be_inlined() ) {
        my $code = $coercion-&gt;inline_coercion('$_[0]');
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a coercion from one type to another. Internally, a coercion is a piece of code that takes a value of one type returns a new value of a new type. For example, a coercion from c&lt;Num&gt; to &quot;Int&quot; might round a number to its nearest integer and return that integer.</p>
<p>Coercions can be implemented either as a simple subroutine reference or as an inline generator subroutine. Using an inline generator is faster but more complicated.</p> <h2>API</h2>
<p>This class provides the following methods.</p> <h3>Specio::Coercion-&gt;new( ... )</h3>
<p>This method creates a new coercion object. It accepts the following named parameters:</p>
<ul> <li>from =&gt; $type <p>The type this coercion is from. The type must be an object which does the Specio::Constraint::Role::Interface interface.</p> <p>This parameter is required.</p> </li> <li>to =&gt; $type <p>The type this coercion is to. The type must be an object which does the Specio::Constraint::Role::Interface interface.</p> <p>This parameter is required.</p> </li> <li>coercion =&gt; sub { ... } <p>A subroutine reference implementing the coercion. It will be called as a method on the object and passed a single argument, the value to coerce.</p> <p>It should return the new value.</p> <p>This parameter is mutually exclusive with &quot;inline_generator&quot;.</p> <p>Either this parameter or the &quot;inline_generator&quot; parameter is required.</p> <p>You can also pass this option with the key &quot;using&quot; in the parameter list.</p> </li> <li>inline_generator =&gt; sub { ... } <p>This should be a subroutine reference which returns a string containing a single term. This code should <i>not</i> end in a semicolon. This code should implement the coercion.</p> <p>The generator will be called as a method on the coercion with a single argument. That argument is the name of the variable being coerced, something like '$_[0]' or '$var'.</p> <p>This parameter is mutually exclusive with &quot;coercion&quot;.</p> <p>Either this parameter or the &quot;coercion&quot; parameter is required.</p> <p>You can also pass this option with the key &quot;inline&quot; in the parameter list.</p> </li> <li>inline_environment =&gt; {} <p>This should be a hash reference of variable names (with sigils) and values for that variable. The values should be <i>references</i> to the values of the variables.</p> <p>This environment will be used when compiling the coercion as part of a subroutine. The named variables will be captured as closures in the generated subroutine, using Eval::Closure.</p> <p>It should be very rare to need to set this in the constructor. It's more likely that a special coercion subclass would need to provide values that it generates internally.</p> <p>This parameter defaults to an empty hash reference.</p> </li> <li>declared_at =&gt; $declared_at <p>This parameter must be a Specio::DeclaredAt object.</p> <p>This parameter is required.</p> </li>
</ul> <h3>$coercion-&gt;<b>from()</b>, $coercion-&gt;<b>to()</b>, $coercion-&gt;<b>declared_at()</b></h3>
<p>These methods are all read-only attribute accessors for the corresponding attribute.</p> <h3>$coercion-&gt;description</h3>
<p>This returns a string describing the coercion. This includes the names of the to and from type and where the coercion was declared, so you end up with something like 'coercion from Foo to Bar declared in package My::Lib (lib/My/Lib.pm) at line 42'.</p> <h3>$coercion-&gt;coerce($value)</h3>
<p>Given a value of the right &quot;from&quot; type, returns a new value of the &quot;to&quot; type.</p>
<p>This method does not actually check that the types of given or return values.</p> <h3>$coercion-&gt;inline_coercion($var)</h3>
<p>Given a variable name like '$_[0]' this returns a string with code for the coercion.</p>
<p>Note that this method will die if the coercion does not have an inline generator.</p> <h3>$coercion-&gt;<b>can_be_inlined()</b></h3>
<p>This returns true if the coercion has an inline generator <i>and</i> the constraint it is from can be inlined. This exists primarily for the benefit of the inline_coercion_and_check() method for type constraint object.</p> <h3>$coercion-&gt;<b>inline_environment()</b></h3>
<p>This returns a hash defining the variables that need to be closed over when inlining the coercion. The keys are full variable names like '$foo' or '@bar'. The values are <i>references</i> to a variable of the matching type.</p> <h3>$coercion-&gt;<b>clone()</b></h3>
<p>Returns a clone of this object.</p> <h3>$coercion-&gt;clone_with_new_to($new_to_type)</h3>
<p>This returns a clone of the coercion, replacing the &quot;to&quot; type with a new one. This is intended for use when the to type itself is being cloned as part of importing that type. We need to make sure the newly cloned coercion has the newly cloned type as well.</p> <h2>ROLES</h2>
<p>This class does the Specio::Role::Inlinable role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
