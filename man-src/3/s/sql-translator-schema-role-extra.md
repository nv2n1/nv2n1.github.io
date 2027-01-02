---
title: "SQL::Translator::Schema::Role::Extra(3)"
name: "sql-translator-schema-role-extra"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-role-extra/"
description: "SQL::Translator::Schema::Role::Extra – \"extra\" attribute for schema classes"
---

<p>SQL::Translator::Schema::Role::Extra – &quot;extra&quot; attribute for schema classes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with qw(SQL::Translator::Schema::Role::Extra);</code></pre><h2>DESCRIPTION</h2>
<p>This role provides methods to set and get a hashref of extra attributes for schema objects.</p> <h2>METHODS</h2> <h3>extra</h3>
<p>Get or set the objects &quot;extra&quot; attributes (e.g., &quot;ZEROFILL&quot; for MySQL fields). Call with no args to get all the extra data. Call with a single name arg to get the value of the named extra attribute, returned as a scalar. Call with a hash or hashref to set extra attributes. Returns a hash or a hashref.</p>

<pre>  $field-&gt;extra( qualifier =&gt; 'ZEROFILL' );
  $qualifier = $field-&gt;extra('qualifier');
  %extra = $field-&gt;extra;
  $extra = $field-&gt;extra;
</pre> <h3>remove_extra</h3>
<p>&quot;extra&quot; can only be used to get or set &quot;extra&quot; attributes but not to remove some. Call with no args to remove all extra attributes that have been set before. Call with a list of key names to remove certain extra attributes only.</p>

<pre>  # remove all extra attributes
  $field-&gt;remove_extra();
  # remove timezone and locale attributes only
  $field-&gt;remove_extra(qw/timezone locale/);
</pre>
