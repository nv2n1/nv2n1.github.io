---
title: "DBIx::Class::Helper::Row::StorageValues(3)"
name: "dbix-class-helper-row-storagevalues"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-storagevalues/"
description: "DBIx::Class::Helper::Row::StorageValues – Keep track of stored vs in-memory row values"
---

<p>DBIx::Class::Helper::Row::StorageValues – Keep track of stored vs in-memory row values</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::BlogPost;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw(Helper::Row::StorageValues));
 __PACKAGE__-&gt;table('BlogPost');
 __PACKAGE__-&gt;add_columns(
    id =&gt; {
       data_type         =&gt; 'integer',
       is_auto_increment =&gt; 1,
    },
    title =&gt; {
       data_type          =&gt; 'varchar',
       length             =&gt; 32,
       keep_storage_value =&gt; 1,
    },
    body =&gt; {
       data_type =&gt; 'text',
    },
 );
 1;
 # elsewhere:
 my $post = $blog_rs-&gt;create({
   title =&gt; 'Components for fun and profit',
   body  =&gt; '...',
 });
 $post-&gt;title('Components for fun');
 warn sprintf 'Changing title from %s to %s',
   $post-&gt;storage_value('title'), $post-&gt;title;
 $post-&gt;update;</code></pre><h2>DESCRIPTION</h2>
<p>This component keeps track of the value for a given column in the database. If you change the column's value and do not call &quot;update&quot;, the &quot;storage_value&quot; will be different; once &quot;update&quot; is called the &quot;storage_value&quot; will be set to the value of the accessor. Note that the fact that it uses the accessor is an important distinction. If you are using DBIx::Class::FilterColumn or DBIx::Class::InflateColumn it will get the non-storage or inflated values, respectively.</p> <h2>METHODS</h2> <h3>_has_storage_value</h3>
<pre> $self-&gt;_has_storage_value('colname')
</pre>
<p>returns true if we should store the storage value from the database. Override this if you'd like to enable storage on all integers or something like that:</p>

<pre> sub _has_storage_value {
    my ( $self, $column ) = @_;
    my $info = $self-&gt;column_info($column);
    return defined $info-&gt;{data_type} &amp;&amp; $info-&gt;{data_type} eq 'integer';
 }
</pre> <h3>storage_value_columns</h3>
<pre> $self-&gt;storage_value_columns
</pre>
<p>returns a list of columns to store</p> <h3>get_storage_value</h3>
<pre> $self-&gt;get_storage_value('colname')
</pre>
<p>returns the value for that column which is in storage</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
