---
title: "DBIx::Class::ResultSetManager(3)"
name: "dbix-class-resultsetmanager"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultsetmanager/"
description: "DBIx::Class::ResultSetManager – scheduled for deletion in 09000"
---

<p>DBIx::Class::ResultSetManager – scheduled for deletion in 09000</p> <h2>DESCRIPTION</h2>
<p>DBIx::Class::ResultSetManager never left experimental status and has now been DEPRECATED. This module will be deleted in 09000 so please migrate any and all code using it to explicit resultset classes using either __PACKAGE__-&gt;resultset_class(...) calls or by switching from using DBIx::Class::Schema-&gt;<b>load_classes()</b> to <b>load_namespaces()</b> and creating appropriate My::Schema::ResultSet::* classes for it to pick up.&quot;;</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
