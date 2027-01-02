---
title: "DBIx::Class::PK::Auto(3)"
name: "dbix-class-pk-auto"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-pk-auto/"
description: "DBIx::Class::PK::Auto – Automatic primary key class"
---

<p>DBIx::Class::PK::Auto – Automatic primary key class</p> <h2>SYNOPSIS</h2>
<pre><code>use base 'DBIx::Class::Core'; __PACKAGE__-&gt;set_primary_key('id');</code></pre><h2>DESCRIPTION</h2>
<p>This class overrides the insert method to get automatically incremented primary keys.</p>
<p>PK::Auto is now part of Core.</p>
<p>See DBIx::Class::Manual::Component for details of component interactions.</p> <h2>LOGIC</h2>
<p>&quot;PK::Auto&quot; does this by letting the database assign the primary key field and fetching the assigned value afterwards.</p> <h2>METHODS</h2> <h3>insert</h3>
<p>The code that was handled here is now in Row for efficiency.</p> <h3>sequence</h3>
<p>The code that was handled here is now in ResultSource, and is being proxied to Row as well.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
