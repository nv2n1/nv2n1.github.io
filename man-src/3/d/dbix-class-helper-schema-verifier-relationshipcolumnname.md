---
title: "DBIx::Class::Helper::Schema::Verifier::RelationshipColumnName(3)"
name: "dbix-class-helper-schema-verifier-relationshipcolumnname"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-verifier-relationshipcolumnname/"
description: "DBIx::Class::Helper::Schema::Verifier::RelationshipColumnName – Verify that relationships and column names are distinct"
---

<p>DBIx::Class::Helper::Schema::Verifier::RelationshipColumnName – Verify that relationships and column names are distinct</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::Verifier::RelationshipColumnName');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Helper::Schema::Verifier::RelationshipColumnName&quot; verifies that none of your columns have the same name as a relationship. If you create a relationship that has the same name as a column, to access the column you will be forced to use &quot;get_column&quot;, additionally it is just confusing having them be the same name. What I tend to do is define the columns to be something like &quot;user_id&quot; and have the relationship then be simply &quot;user&quot;.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
