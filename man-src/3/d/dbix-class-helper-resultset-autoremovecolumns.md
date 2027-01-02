---
title: "DBIx::Class::Helper::ResultSet::AutoRemoveColumns(3)"
name: "dbix-class-helper-resultset-autoremovecolumns"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-autoremovecolumns/"
description: "DBIx::Class::Helper::ResultSet::AutoRemoveColumns – Automatically remove columns from a ResultSet"
---

<p>DBIx::Class::Helper::ResultSet::AutoRemoveColumns – Automatically remove columns from a ResultSet</p> <h2>SYNOPSIS</h2>
<pre><code> package MySchema::Result::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;table('KittenRobot');
 __PACKAGE__-&gt;add_columns(
    id =&gt; {
       data_type         =&gt; 'integer',
       is_auto_increment =&gt; 1,
    },
    kitten =&gt; {
       data_type         =&gt; 'integer',
    },
    robot =&gt; {
       data_type         =&gt; 'text',
       is_nullable       =&gt; 1,
    },
    your_mom =&gt; {
       data_type         =&gt; 'blob',
       is_nullable       =&gt; 1,
       remove_column     =&gt; 0,
    },
 );
 1;
 package MySchema::ResultSet::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet::AutoRemoveColumns');</code></pre><h2>DESCRIPTION</h2>
<p>This component automatically removes &quot;heavy-weight&quot; columns. To be specific, columns of type &quot;text&quot;, &quot;ntext&quot;, &quot;blob&quot;, &quot;clob&quot;, or &quot;bytea&quot;. You may use the &quot;remove_column&quot; key in the column info to specify directly whether or not to remove the column automatically. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>METHODS</h2> <h3>_should_column_fetch</h3>
<pre> $self-&gt;_should_column_fetch('kitten')
</pre>
<p>returns true if a column should be fetched or not. This fetches a column if it is not of type &quot;text&quot;, &quot;ntext&quot;, &quot;blob&quot;, &quot;clob&quot;, or &quot;bytea&quot; or the &quot;remove_column&quot; is set to true. If you only wanted to explicitly state which columns to remove you might override this method like this:</p>

<pre> sub _should_column_fetch {
    my ( $self, $column ) = @_;
    my $info = $self-&gt;result_source-&gt;column_info($column);
    return exists $info-&gt;{remove_column}
        ? $info-&gt;{remove_column}
        : 0;
 }
</pre> <h3>fetchable_columns</h3>
<p>simply returns a list of columns that are fetchable.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
