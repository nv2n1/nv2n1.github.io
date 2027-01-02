---
title: "DBIx::Class::InflateColumn::Serializer(3)"
name: "dbix-class-inflatecolumn-serializer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-serializer/"
description: "DBIx::Class::InflateColumn::Serializer – Inflators to serialize data structures for DBIx::Class"
---

<p>DBIx::Class::InflateColumn::Serializer – Inflators to serialize data structures for DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MySchema::Table;
  use base 'DBIx::Class';
  __PACKAGE__-&gt;load_components('InflateColumn::Serializer', 'Core');
  __PACKAGE__-&gt;add_columns(
    'data_column' =&gt; {
      'data_type' =&gt; 'VARCHAR',
      'size'      =&gt; 255,
      'serializer_class'   =&gt; 'JSON'
    }
  );</code></pre><p>Then in your code...</p><pre><code>  my $struct = { 'I' =&gt; { 'am' =&gt; 'a struct' };
  $obj-&gt;data_column($struct);
  $obj-&gt;update;</code></pre><p>And you can recover your data structure with:</p><pre><code>  my $obj = ...-&gt;find(...);
  my $struct = $obj-&gt;data_column;</code></pre><p>The data structures you assign to "data_column" will be saved in the database in JSON format.</p><h2>DESCRIPTION</h2>
<p>These modules help you store and access serialized data structures in the columns of your DB from your DBIx::Classes. They are inspired from the DBIx::Class::Manual::FAQ and the DBIC test suite, and provide a bit more protection than the inflators proposed in the FAQ. The intention is to provide a suite of well proven and reusable inflators and deflators to complement DBIx::Class.</p>
<p>Added features for these inflators are: <br/> - throw an exception if the serialization doesn't fit in the field <br/> - throw an exception if the deserialization results in an error</p>
<p>Right now there are three serializers: <br/> - Storable <br/> - JSON <br/> - YAML</p> <h2>USAGE</h2>
<p>1. Choose your serializer: JSON, YAML or Storable</p>
<p>2. Add 'InflateColumn::Serializer' into the load_components of your table class</p>
<p>3. add 'serializer_class' =&gt; SERIALIZER to the properties of the column that you want to (de/i)nflate <br/> with the SERIALIZER class.</p> <h2>NOTES</h2>
<p>As stated in the DBIC FAQ: &quot;Be careful not to overuse this capability, however. If you find yourself depending more and more on some data within the inflated column, then it may be time to factor that data out.&quot;</p> <h2>AUTHOR</h2>
<pre>    Jose Luis Martinez
    CPAN ID: JLMARTIN
    CAPSiDE
    jlmartinez@capside.com
    http://www.pplusdomain.net
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>THANKS</h2>
<p>Matt S Trout for his valuable feedback</p>
<p>Ask Bjorn Hansen</p>
<p>Karen Etheridge</p> <h2>SEE ALSO</h2>
<p>DBIx::Class, DBIx::Class::Manual::FAQ</p>
