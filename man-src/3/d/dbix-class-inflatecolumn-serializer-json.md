---
title: "DBIx::Class::InflateColumn::Serializer::JSON(3)"
name: "dbix-class-inflatecolumn-serializer-json"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-serializer-json/"
description: "DBIx::Class::InflateColumn::Serializer::JSON – JSON Inflator"
---

<p>DBIx::Class::InflateColumn::Serializer::JSON – JSON Inflator</p> <h2>SYNOPSIS</h2>
<pre><code>  package MySchema::Table;
  use base 'DBIx::Class';
  __PACKAGE__-&gt;load_components('InflateColumn::Serializer', 'Core');
  __PACKAGE__-&gt;add_columns(
    'data_column' =&gt; {
      'data_type' =&gt; 'VARCHAR',
      'size'      =&gt; 255,
      'serializer_class'   =&gt; 'JSON',
      'serializer_options' =&gt; { allow_blessed =&gt; 1, convert_blessed =&gt; 1, pretty =&gt; 1 },    # optional
    }
  );</code></pre><p>Then in your code...</p><pre><code>  my $struct = { 'I' =&gt; { 'am' =&gt; 'a struct' };
  $obj-&gt;data_column($struct);
  $obj-&gt;update;</code></pre><p>And you can recover your data structure with:</p><pre><code>  my $obj = ...-&gt;find(...);
  my $struct = $obj-&gt;data_column;</code></pre><p>The data structures you assign to "data_column" will be saved in the database in JSON format.</p><p>Any arguments included in "serializer_options" will be passed to the JSON::MaybeXS constructor, to be used by the JSON backend for both serializing and deserializing.</p><dl> 
<dt>get_freezer</dt> 
<dd>Called by DBIx::Class::InflateColumn::Serializer to get the routine that serializes the data passed to it. Returns a coderef.</dd> 
<dt>get_unfreezer</dt> 
<dd>Called by DBIx::Class::InflateColumn::Serializer to get the routine that deserializes the data stored in the column. Returns a coderef.</dd>
</dl>
