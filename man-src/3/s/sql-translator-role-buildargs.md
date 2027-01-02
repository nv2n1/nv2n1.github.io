---
title: "SQL::Translator::Role::BuildArgs(3)"
name: "sql-translator-role-buildargs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-role-buildargs/"
description: "SQL::Translator::Role::BuildArgs – Remove undefined constructor arguments"
---

<p>SQL::Translator::Role::BuildArgs – Remove undefined constructor arguments</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with qw(SQL::Translator::Role::BuildArgs);</code></pre><h2>DESCRIPTION</h2>
<p>This Moo::Role wraps BUILDARGS to remove &quot;undef&quot; constructor arguments for backwards compatibility with the old Class::Base-based SQL::Translator::Schema::Object.</p>
