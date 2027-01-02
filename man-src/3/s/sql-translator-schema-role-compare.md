---
title: "SQL::Translator::Schema::Role::Compare(3)"
name: "sql-translator-schema-role-compare"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-role-compare/"
description: "SQL::Translator::Schema::Role::Compare – compare objects"
---

<p>SQL::Translator::Schema::Role::Compare – compare objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
        with qw(SQL::Translator::Schema::Role::Compare);
        $obj-&gt;equals($other);</code></pre><h2>DESCRIPTION</h2>
<p>This Moo::Role provides a method to compare if two objects are the same.</p> <h2>METHODS</h2> <h3>equals</h3>
<p>Determines if this object is the same as another.</p>

<pre>  my $isIdentical = $object1-&gt;equals( $object2 );
</pre>
