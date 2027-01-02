---
title: "DBIx::Class::Helper::Row::NumifyGet(3)"
name: "dbix-class-helper-row-numifyget"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-numifyget/"
description: "DBIx::Class::Helper::Row::NumifyGet – Force numeric \"context\" on numeric columns"
---

<p>DBIx::Class::Helper::Row::NumifyGet – Force numeric &quot;context&quot; on numeric columns</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::Foo_Bar;
 __PACKAGE__-&gt;load_components(qw{Helper::Row::NumifyGet Core});
 __PACKAGE__-&gt;table('Foo');
 __PACKAGE__-&gt;add_columns(
    foo =&gt; {
       data_type         =&gt; 'integer',
       is_nullable       =&gt; 0,
       is_numeric        =&gt; 1,
    },
 );
 sub TO_JSON {
    return {
       foo =&gt; $self-&gt;foo,  # this becomes 0 instead of "0" due to context
    }
 }</code></pre><h2>METHODS</h2> <h3>get_column</h3>
<p>This is the method that &quot;converts&quot; the values. It just checks for &quot;is_numeric&quot; and if that is true it will numify the value.</p> <h3>get_columns</h3>
<p>This method also &quot;converts&quot; values, but this one is called a lot more rarely. Again, It just checks for &quot;is_numeric&quot; and if that is true it will numify the value.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
