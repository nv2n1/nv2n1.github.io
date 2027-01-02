---
title: "DBIx::Class::DynamicDefault(3)"
name: "dbix-class-dynamicdefault"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-dynamicdefault/"
description: "DBIx::Class::DynamicDefault – Automatically set and update fields"
---

<p>DBIx::Class::DynamicDefault – Automatically set and update fields</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Schema::SomeTable;
  __PACKAGE__-&gt;load_components(qw/DynamicDefault ... Core/);
  __PACKAGE__-&gt;add_columns(
          quux          =&gt; { data_type =&gt; 'integer' },
          quux_plus_one =&gt; { data_type =&gt; 'integer',
                             dynamic_default_on_create =&gt; \&amp;quux_plus_one_default,
                             dynamic_default_on_update =&gt; 'quux_plus_one_default', },
          last_changed  =&gt; { data_type =&gt; 'integer',
                             dynamic_default_on_create =&gt; 'now',
                             dynamic_default_on_update =&gt; 'now, },
  );
  sub quux_plus_one_default {
      my ($self) = @_;
      return $self-&gt;quux + 1;
  }
  sub now {
      return DateTime-&gt;now-&gt;epoch;
  }</code></pre><p>Now, any update or create actions will set the specified columns to the value returned by the callback you specified as a method name or code reference.</p><h2>DESCRIPTION</h2>
<p>Automatically set and update fields with values calculated at runtime.</p> <h2>OPTIONS</h2> <h3>dynamic_default_on_create</h3>
<pre>  dynamic_default_on_create =&gt; sub { ... }
  dynamic_default_on_create =&gt; 'method_name'
</pre>
<p>When inserting a new row all columns with the &quot;dynamic_default_on_create&quot; option will be set to the return value of the specified callback unless the columns value has been explicitly set. The callback, that'll be invoked with the row object as its only argument, may be a code reference or a method name.</p> <h3>dynamic_default_on_update</h3>
<pre>  dynamic_default_on_update =&gt; sub { ... }
  dynamic_default_on_update =&gt; 'method_name'
</pre>
<p>When updating a row all columns with the &quot;dynamic_default_on_update&quot; option will be set to the return value of the specified callback unless the columns value has been explicitly set.</p>
<p>Columns will only be altered if other dirty columns exist. See &quot;always_update&quot; on how to change this.</p> <h3>always_update</h3>
<pre>  always_update =&gt; 1
</pre>
<p>When setting &quot;always_update&quot; to 1 &quot;dynamic_default_on_update&quot; callbacks will always be invoked, even if no other columns are dirty.</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
