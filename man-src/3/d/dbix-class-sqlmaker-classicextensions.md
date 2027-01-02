---
title: "DBIx::Class::SQLMaker::ClassicExtensions(3)"
name: "dbix-class-sqlmaker-classicextensions"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-sqlmaker-classicextensions/"
description: "DBIx::Class::SQLMaker::ClassicExtensions – Class containing generic enhancements to SQL::Abstract::Classic"
---

<p>DBIx::Class::SQLMaker::ClassicExtensions – Class containing generic enhancements to SQL::Abstract::Classic</p> <h2>DESCRIPTION</h2>
<p>This module is not intended to be used standalone. Instead it represents a quasi-role, that one would &quot;mix in&quot; via classic @ISA inheritance into a DBIx::Class::SQLMaker-like provider. See &quot;connect_call_rebase_sqlmaker&quot; in DBIx::Class::Storage::DBI for more info.</p>
<p>Currently the enhancements over SQL::Abstract::Classic are:</p>
<ul> <li>Support for &quot;JOIN&quot; statements (via extended &quot;table/from&quot; support)</li> <li>Support of functions in &quot;SELECT&quot; lists</li> <li>&quot;GROUP BY&quot;/&quot;HAVING&quot; support (via extensions to the order_by parameter)</li> <li>A rudimentary multicolumn IN operator</li> <li>Support of &quot;...FOR UPDATE&quot; type of select statement modifiers</li>
</ul> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
