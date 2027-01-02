---
title: "DBIx::Class::Helper::Row::OnColumnMissing(3)"
name: "dbix-class-helper-row-oncolumnmissing"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-oncolumnmissing/"
description: "DBIx::Class::Helper::Row::OnColumnMissing – Configurably handle access of missing columns"
---

<p>DBIx::Class::Helper::Row::OnColumnMissing – Configurably handle access of missing columns</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::Account;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw(Helper::Row::OnColumnMissing));
 __PACKAGE__-&gt;table('Account');
 __PACKAGE__-&gt;add_columns(
    id =&gt; {
       data_type         =&gt; 'integer',
       is_auto_increment =&gt; 1,
    },
    name =&gt; {
       data_type =&gt; 'varchar',
       size =&gt; 25,
    },
    book =&gt; { data_type =&gt; 'text' },
 );
 sub on_column_missing { 'die' }
 1;</code></pre><p>Or with DBIx::Class::Candy:</p><pre><code> package MyApp::Schema::Result::Account;
 use DBIx::Class::Candy -components =&gt; ['Helper::Row::OnColumnMissing'];
 table 'Account';
 column id =&gt; {
    data_type         =&gt; 'integer',
    is_auto_increment =&gt; 1,
 };
 column amount =&gt; {
    data_type          =&gt; 'float',
    keep_storage_value =&gt; 1,
 };
 column book =&gt; { data_type =&gt; 'text' };
 sub on_column_missing { 'die' }
 1;</code></pre><p>Elsewhere:</p><pre><code> my $row = $rs-&gt;search(undef, { columns =&gt; [qw( id name )] })-&gt;one_row;
 $row-&gt;book # dies</code></pre><h2>DESCRIPTION</h2>
<p>This module is written to handle the odd condition where you have limited the columns retrieved from the database but accidentally access one of the ones not included. It is configurable by tweaking the &quot;on_column_missing&quot; return value.</p> <h2>MODES</h2>
<p>You specify the &quot;mode&quot; by returning the &quot;mode&quot; from the &quot;on_column_missing&quot; method. By default the &quot;mode&quot; returned is &quot;warn&quot;.</p>
<p>The predefined modes are:</p>
<dl> 
<dt>&quot;die&quot;</dt> 
<dd>Dies with &quot;Column $name has not been loaded&quot;.</dd> 
<dt>&quot;warn&quot;</dt> 
<dd>Warns with &quot;Column $name has not been loaded&quot;.</dd> 
<dt>&quot;nothing&quot;</dt> 
<dd>Does nothing</dd>
</dl>
<p>You can predefine more modes by defining methods named &quot;on_column_$mode&quot;, and also override the default modes by overriding the corresponding methods. If you need ad-hoc behavior you can return a code reference and that will be called as a method on the object.</p> <h3>ADVANCED USAGE</h3>
<p>If for some reason you find that you need to change your &quot;mode&quot; at runtime, you can always replace the &quot;on_column_missing&quot; with an accessor. For example:</p>

<pre> __PACKAGE__-&gt;mk_group_accessors(inherited =&gt; 'on_column_missing');
 __PACKAGE__-&gt;on_column_missing('warn');
</pre>
<p>Elsewhere:</p>

<pre> $row-&gt;on_column_missing('die');
</pre>
<p>If you are especially crazy you could even do something like this:</p>

<pre> $row-&gt;on_column_missing(sub {
    my ($self, $column) = @_;
    $self
       -&gt;result_source
       -&gt;resultset
       -&gt;search({ id =&gt; $self-&gt;id })
       -&gt;get_column($column)
       -&gt;single
 });
</pre>
<p>Though if you do that I would make it a named mode (maybe &quot;retrieve&quot;?)</p> <h2>THANKS</h2>
<p>Thanks ZipRecruiter &lt;https://www.ziprecruiter.com&gt; for funding the development of this module.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
