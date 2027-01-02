---
title: "SQL::Abstract::Role::Plugin(3)"
name: "sql-abstract-role-plugin"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-abstract-role-plugin/"
description: "SQL::Abstract::Role::Plugin – helpful methods for plugin authors"
---

<p>SQL::Abstract::Role::Plugin – helpful methods for plugin authors</p> <h2>METHODS</h2> <h3>apply_to</h3>
<p>Applies the plugin to an SQL::Abstract object.</p> <h3>register_extensions</h3>
<p>Provided by the plugin, registers its extensions to the sqla object.</p> <h3>cb</h3>
<p>Creates a callback to call a method on the plugin.</p> <h3>register</h3>
<p>Calls methods on the sqla object with arguments wrapped as callbacks.</p> <h3>sqla</h3>
<p>Available only during plugin callback executions, contains the currently active SQL::Abstract object.</p>
