---
title: "DBIx::Class::Helper::ResultSet::Util(3)"
name: "dbix-class-helper-resultset-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-util/"
description: "DBIx::Class::Helper::ResultSet::Util – Helper utilities for DBIx::Class ResultSets"
---

<p>DBIx::Class::Helper::ResultSet::Util – Helper utilities for DBIx::Class ResultSets</p> <h2>DESCRIPTION</h2>
<p>These functions will slowly become the core implementations of many existing components. The reason for this is that often you are not able to or unwilling to add a component to an object, as adding the component fundamentally changes the object. If instead you merely act on the object with a subroutine you are not committing as seriously.</p> <h2>EXPORTS</h2> <h3>correlate</h3>
<pre> correlate($author_rs, 'books')
</pre>
<p>This function allows you to correlate a resultset with one of it's relationships. It takes the ResultSet and relationship name as arguments. See &quot;SYNOPSIS&quot; in DBIx::Class::Helper::ResultSet::CorrelateRelationship for an in depth example.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
