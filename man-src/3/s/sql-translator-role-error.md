---
title: "SQL::Translator::Role::Error(3)"
name: "sql-translator-role-error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-role-error/"
description: "SQL::Translator::Role::Error – Error setter/getter for objects and classes"
---

<p>SQL::Translator::Role::Error – Error setter/getter for objects and classes</p> <h2>SYNOPSIS</h2>
<p>In the class consuming the role:</p><pre><code>    package Foo;
    use Moo;
    with qw(SQL::Translator::Role::Error);
    sub foo {
        ...
        return $self-&gt;error("Something failed")
            unless $some_condition;
        ...
    }</code></pre><p>In code using the class:</p><pre><code>    Foo-&gt;foo or die Foo-&gt;error;
    # or
    $foo-&gt;foo or die $foo-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>This Moo::Role provides a method for getting and setting error on a class or object.</p> <h2>METHODS</h2> <h3>$object_or_class-&gt;error([$message])</h3>
<p>If called with an argument, sets the error message and returns undef, otherwise returns the message.</p>
<p>As an implementation detail, for compatibility with Class::Base, the message is stored in &quot;$object-&gt;{_ERROR}&quot; or $Class::ERROR, depending on whether the invocant is an object.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;Error Handling&quot; in Class::Base</dd>
</dl>
