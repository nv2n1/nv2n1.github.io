---
title: "DBIx::Class::Helpers::Util(3)"
name: "dbix-class-helpers-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helpers-util/"
description: "DBIx::Class::Helpers::Util – Helper utilities for DBIx::Class components"
---

<p>DBIx::Class::Helpers::Util – Helper utilities for DBIx::Class components</p> <h2>SYNOPSIS</h2>
<pre><code> use DBIx::Class::Helpers::Util ':all';
 my ($namespace, $class) = get_namespace_parts('MyApp:Schema::Person');
 is $namespace, 'MyApp::Schema';
 is $class, 'Person';
 if (is_load_namespaces('MyApp::Schema::Result::Person')) {
   print 'correctly structured project';
 }
 if (is_not_load_namespaces('MyApp::Schema::Person')) {
   print 'incorrectly structured project';
 }
 if (assert_similar_namespaces('MyApp::Schema::Person', 'FooApp::Schema::People')) {
   print 'both projects are structured similarly';
 }
 if (assert_similar_namespaces('MyApp::Schema::Result::Person', 'FooApp::Schema::Result::People')) {
   print 'both projects are structured similarly';
 }
 # in a resultset
 sub search {
    my ($self, $search, $attrs) = @_;
    $attrs-&gt;{order_by} = order_by_visitor($attrs-&gt;{order_by}, sub {
       my $field = shift;
       return 'foo_bar' if $field eq 'foo.bar';
       return $field;
    }) if $attrs &amp;&amp; $attrs-&gt;{order_by};
    $self-&gt;next::method($search, $attrs);
 }
 # in schema
 sub connection {
    my $self = shift;
    my $args = normalize_connect_info(@_);
    $args-&gt;{quote_names} = 1;
    $self-&gt;next::method($args)
 }</code></pre><h2>DESCRIPTION</h2>
<p>A collection of various helper utilities for DBIx::Class stuff. Probably only useful for components.</p> <h2>EXPORTS</h2> <h3>order_by_visitor</h3>
<p>This function allows you to easily transform &quot;order_by&quot; clauses. See &quot;SYNOPSIS&quot; for example.</p> <h3>get_namespace_parts</h3>
<p>Returns the namespace and class name of a package. See &quot;SYNOPSIS&quot; for example.</p> <h3>is_load_namespaces</h3>
<p>Returns true if a package is structured in a way that would work for load_namespaces. See &quot;SYNOPSIS&quot; for example.</p> <h3>is_not_load_namespaces</h3>
<p>Returns true if a package is structured in a way that would not work for load_namespaces. See &quot;SYNOPSIS&quot; for example.</p> <h3>assert_similar_namespaces</h3>
<p>Dies if both packages are structured in the same way. The same means both are load_namespaces or both are not. See &quot;SYNOPSIS&quot; for example.</p> <h3>normalize_connect_info</h3>
<p>Takes all of the various and interesting forms that can be passed to connect and normalizes them into the final and simplest form, a single hashref.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
