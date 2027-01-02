---
title: "DBIx::Class::InflateColumn::Serializer::Storable(3)"
name: "dbix-class-inflatecolumn-serializer-storable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-serializer-storable/"
description: "DBIx::Class::InflateColumn::Serializer::Storable – Storable Inflator"
---

<p>DBIx::Class::InflateColumn::Serializer::Storable – Storable Inflator</p> <h2>SYNOPSIS</h2>
<pre><code>  package MySchema::Table;
  use base 'DBIx::Class';
  __PACKAGE__-&gt;load_components('InflateColumn::Serializer', 'Core');
  __PACKAGE__-&gt;add_columns(
    'data_column' =&gt; {
      'data_type' =&gt; 'VARCHAR',
      'size'      =&gt; 255,
      'serializer_class'   =&gt; 'Storable'
    }
  );</code></pre><p>Then in your code...</p><pre><code>  my $struct = { 'I' =&gt; { 'am' =&gt; 'a struct' };
  $obj-&gt;data_column($struct);
  $obj-&gt;update;</code></pre><p>And you can recover your data structure with:</p><pre><code>  my $obj = ...-&gt;find(...);
  my $struct = $obj-&gt;data_column;</code></pre><p>The data structures you assign to "data_column" will be saved in the database in Storable format.</p><dl> 
<dt>get_freezer</dt> 
<dd>Called by DBIx::Class::InflateColumn::Serializer to get the routine that serializes the data passed to it. Returns a coderef.</dd> 
<dt>get_unfreezer</dt> 
<dd>Called by DBIx::Class::InflateColumn::Serializer to get the routine that deserializes the data stored in the column. Returns a coderef.</dd>
</dl>
