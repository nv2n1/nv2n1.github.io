---
title: "DBIx::Class::Helper::ResultSet::ResultClassDWIM(3)"
name: "dbix-class-helper-resultset-resultclassdwim"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-resultclassdwim/"
description: "DBIx::Class::Helper::ResultSet::ResultClassDWIM – result_class => '::HRI' == WIN"
---

<p>DBIx::Class::Helper::ResultSet::ResultClassDWIM – result_class =&gt; '::HRI' == WIN</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Foo;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::ResultClassDWIM});
 ...
 1;</code></pre><p>And then elsewhere:</p><pre><code> my $data = $schema-&gt;resultset('Foo')-&gt;search({
      name =&gt; 'frew'
   }, {
      result_class =&gt; '::HRI'
   })-&gt;all;</code></pre><h2>DESCRIPTION</h2>
<p>This component allows you to prefix your &quot;result_class&quot; with &quot;::&quot; to indicate that it should use the default namespace, namely, &quot;DBIx::Class::ResultClass::&quot;.</p>
<p>&quot;::HRI&quot; has been hardcoded to work. Of course &quot;::HashRefInflator&quot; would also work fine.</p>
<p>See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
