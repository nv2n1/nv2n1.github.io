---
title: "DBIx::Class::Schema::Loader::DBI::Writing(3)"
name: "dbix-class-schema-loader-dbi-writing"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbi-writing/"
description: "DBIx::Class::Schema::Loader::DBI::Writing – Loader subclass writing guide for DBI"
---

<p>DBIx::Class::Schema::Loader::DBI::Writing – Loader subclass writing guide for DBI</p> <h2>SYNOPSIS</h2>
<pre><code>    package DBIx::Class::Schema::Loader::DBI::Foo;
    # THIS IS JUST A TEMPLATE TO GET YOU STARTED.
    use strict;
    use warnings;
    use base 'DBIx::Class::Schema::Loader::DBI';
    use mro 'c3';
    sub _table_uniq_info {
        my ($self, $table) = @_;
        # ... get UNIQUE info for $table somehow
        # and return a data structure that looks like this:
        return [
             [ 'keyname' =&gt; [ 'colname' ] ],
             [ 'keyname2' =&gt; [ 'col1name', 'col2name' ] ],
             [ 'keyname3' =&gt; [ 'colname' ] ],
        ];
        # Where the "keyname"'s are just unique identifiers, such as the
        # name of the unique constraint, or the names of the columns involved
        # concatenated if you wish.
    }
    sub _table_comment {
        my ( $self, $table ) = @_;
        return 'Comment';
    }
    sub _column_comment {
        my ( $self, $table, $column_number ) = @_;
        return 'Col. comment';
    }
    1;</code></pre><h2>DETAILS</h2>
<p>The only required method for new subclasses is &quot;_table_uniq_info&quot;, as there is not (yet) any standardized, DBD-agnostic way for obtaining this information from DBI.</p>
<p>The base DBI Loader contains generic methods that *should* work for everything else in theory, although in practice some DBDs need to override one or more of the other methods. The other methods one might likely want to override are: &quot;_table_pk_info&quot;, &quot;_table_fk_info&quot;, &quot;_tables_list&quot; and &quot;_extra_column_info&quot;. See the included DBD drivers for examples of these.</p>
<p>To import comments from the database you need to implement &quot;_table_comment&quot;, &quot;_column_comment&quot;</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
