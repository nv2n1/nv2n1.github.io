---
title: "DBIx::Class::Helper::Schema::Verifier::Parent(3)"
name: "dbix-class-helper-schema-verifier-parent"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-verifier-parent/"
description: "DBIx::Class::Helper::Schema::Verifier::Parent – Verify that the Results and ResultSets have the correct base class"
---

<p>DBIx::Class::Helper::Schema::Verifier::Parent – Verify that the Results and ResultSets have the correct base class</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::Verifier::Parent');
 sub base_result    { 'MyApp::Schema::Result'    }
 sub base_resultset { 'MyApp::Schema::ResultSet' }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Helper::Schema::Verifier::Parent&quot; verifies that all of your results and resultsets use the base class that you specify.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
