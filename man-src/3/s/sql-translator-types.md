---
title: "SQL::Translator::Types(3)"
name: "sql-translator-types"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-types/"
description: "SQL::Translator::Types – Type checking functions"
---

<p>SQL::Translator::Types – Type checking functions</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    use SQL::Translator::Types qw(schema_obj enum);
    has foo =&gt; ( is =&gt; 'rw', isa =&gt; schema_obj('Trigger') );
    has bar =&gt; ( is =&gt; 'rw', isa =&gt; enum([qw(baz quux quuz)], {
        msg =&gt; "Invalid value for bar: '%s'", icase =&gt; 1,
    });</code></pre><h2>DESCRIPTIONS</h2>
<p>This module exports functions that return coderefs suitable for Moo &quot;isa&quot; type checks. Errors are reported using &quot;throw&quot; in SQL::Translator::Utils.</p> <h2>FUNCTIONS</h2> <h3>schema_obj($type)</h3>
<p>Returns a coderef that checks that its arguments is an object of the class &quot;SQL::Translator::Schema::<i>$type</i>&quot;.</p> <h3>enum(\@strings, [$msg | \%parameters])</h3>
<p>Returns a coderef that checks that the argument is one of the provided @strings.</p>
<p><i>Parameters</i></p>
<dl> 
<dt>msg</dt> 
<dd>sprintf string for the error message. If no other parameters are needed, this can be provided on its own, instead of the %parameters hashref. The invalid value is passed as the only argument. Defaults to &quot;Invalid value: '%s'&quot;.</dd> 
<dt>icase</dt> 
<dd>If true, folds the values to lower case before checking for equality.</dd> 
<dt>allow_undef</dt> 
<dd>If true, allow &quot;undef&quot; in addition to the specified strings.</dd> 
<dt>allow_false</dt> 
<dd>If true, allow any false value in addition to the specified strings.</dd>
</dl>
