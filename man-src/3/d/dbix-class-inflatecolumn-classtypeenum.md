---
title: "DBIx::Class::InflateColumn::ClassTypeEnum(3)"
name: "dbix-class-inflatecolumn-classtypeenum"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-classtypeenum/"
description: "DBIx::Class::InflateColumn::ClassTypeEnum – Inflate enum-like columns to your Class::Type::Enum classes"
---

<p>DBIx::Class::InflateColumn::ClassTypeEnum – Inflate enum-like columns to your Class::Type::Enum classes</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Schema::Result::Toast {
    __PACKAGE__-&gt;load_components(qw/ InflateColumn::ClassTypeEnum Core /);
    # Assuming Toast::Status is one of your enum classes...
    use Toast::Status;  # Ensure it is loaded.
    __PACKAGE__-&gt;add_columns(
      status =&gt; {
        data_type =&gt; 'varchar',
        extra     =&gt; {
          enum_class =&gt; 'Toast::Status',
        },
      }
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>Inflate DBIC columns into instances of your Class::Type::Enum classes. The storage &quot;data_type&quot; doesn't matter here, only whether or not enums should inflate/deflate to symbols (strings) or ordinals (integers).</p> <h2>METHODS</h2> <h3>register_column($column, $info)</h3>
<p>This method chains with &quot;register_column&quot; in DBIx::Class::Row and checks for two subkeys inside the &quot;extra&quot; key of the column info:</p>
<dl> 
<dt>enum_class</dt> 
<dd>Required to enable column inflation. Specify the complete class name that this column should be inflated to. It should already be loaded and must be a subclass of Class::Type::Enum.</dd> 
<dt>enum_ordinal_storage</dt> 
<dd>If true, the column is inflated from and deflated to ordinal values.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Class::Type::Enum</li> <li>DBIx::Class::InflateColumn::Object::Enum</li>
</ul> <h2>AUTHOR</h2>
<p>Meredith Howard &lt;mhoward@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Meredith Howard.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
