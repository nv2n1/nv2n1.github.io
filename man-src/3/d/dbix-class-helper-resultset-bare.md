---
title: "DBIx::Class::Helper::ResultSet::Bare(3)"
name: "dbix-class-helper-resultset-bare"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-bare/"
description: "DBIx::Class::Helper::ResultSet::Bare – Get an unsearched ResultSet"
---

<p>DBIx::Class::Helper::ResultSet::Bare – Get an unsearched ResultSet</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::KV;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::Bare});
 sub set_value {
    my ($self, $key, $value) = @_;
    $self-&gt;bare-&gt;create_or_update({
       key =&gt; $key,
       value =&gt; $value,
    });
 }
 1;</code></pre><h2>DESCRIPTION</h2>
<p>Once in a blue moon you will find yourself in the frustrating position of needing a vanilla ResultSet when all you have is a ResultSet that has a search applied to it. That's what this helper is for; it gives you a method to get at an unsearched version of the ResultSet.</p> <h2>METHODS</h2> <h3>&quot;bare&quot;</h3>
<pre> my $plain_rs = $searched_rs-&gt;bare;
</pre>
<p>Takes no arguments and returns the ResultSet as if nothing were searched against it at all.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
