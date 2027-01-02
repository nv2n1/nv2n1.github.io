---
title: "DBIx::Class::Helper::Schema::Verifier::C3(3)"
name: "dbix-class-helper-schema-verifier-c3"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-verifier-c3/"
description: "DBIx::Class::Helper::Schema::Verifier::C3 – Verify that the Results and ResultSets of your Schemata use c3"
---

<p>DBIx::Class::Helper::Schema::Verifier::C3 – Verify that the Results and ResultSets of your Schemata use c3</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::Verifier::C3');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Helper::Schema::Verifier::C3&quot; verifies that all of your results and resultsets use the &quot;c3&quot; &quot;mro&quot;. If you didn't know this was important you know now &lt;https://blog.afoolishmanifesto.com/posts/mros-and-you&gt;. Note: this will probably fail on your schema because DBIx::Class::ResultSet does not use &quot;c3&quot;.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
