---
title: "DBIx::Class::Helper::Schema::Verifier::ColumnInfo(3)"
name: "dbix-class-helper-schema-verifier-columninfo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-verifier-columninfo/"
description: "DBIx::Class::Helper::Schema::Verifier::ColumnInfo – Verify that Results only use approved column_info keys"
---

<p>DBIx::Class::Helper::Schema::Verifier::ColumnInfo – Verify that Results only use approved column_info keys</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::Verifier::ColumnInfo');
 # optionally add some non-standard allowed keys
 sub allowed_column_keys {
   my $self = shift;
   my @keys = $self-&gt;next::method;
   push @keys, qw(is_serializable keep_storage_value remove_column);
   return @keys;
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Helper::Schema::Verifier::ColumnInfo&quot; verifies that none of your columns use non-approved configuration keys. DBIx::Class doesn't do any key verification, so this Helper makes sure you don't get burned by a typo like using &quot;autoincrement&quot; instead of &quot;is_auto_increment&quot;. If your schema uses a non-approved column config key, it will refuse to load and instead offer a hopefully helpful message pointing out the error.</p> <h2>METHODS</h2> <h3><b>allowed_column_keys()</b></h3>
<p>It's entirely possible that you would like to use some non-default config keys, especially if you use some column-extension components. Override this method in your schema and append your new keys to the list returned by the superclass call. The overridden method must return a list of keys.</p>

<pre> sub allowed_column_keys {
   my $self = shift;
   my @keys = $self-&gt;next::method;
   # modify @keys as needed
   return @keys;
 }
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
