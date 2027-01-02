---
title: "SQL::Translator::Schema::Object(3)"
name: "sql-translator-schema-object"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-object/"
description: "SQL::Translator::Schema::Object – Base class for SQL::Translator schema objects"
---

<p>SQL::Translator::Schema::Object – Base class for SQL::Translator schema objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package SQL::Translator::Schema::Foo;
    use Moo;
    extends 'SQL::Translator::Schema::Object';</code></pre><h2>DESCRIPTION</h2>
<p>Base class for Schema objects. A Moo class consuming the following roles.</p>
<dl> 
<dt>SQL::Translator::Role::Error</dt> 
<dd>Provides &quot;$obj-&gt;error&quot;, similar to Class::Base.</dd> 
<dt>SQL::Translator::Role::BuildArgs</dt> 
<dd>Removes undefined constructor arguments, for backwards compatibility.</dd> 
<dt>SQL::Translator::Schema::Role::Extra</dt> 
<dd>Provides an &quot;extra&quot; attribute storing a hashref of arbitrary data.</dd> 
<dt>SQL::Translator::Schema::Role::Compare</dt> 
<dd>Provides an &quot;$obj-&gt;equals($other)&quot; method for testing object equality.</dd>
</dl>
