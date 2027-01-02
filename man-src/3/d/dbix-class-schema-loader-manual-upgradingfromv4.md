---
title: "DBIx::Class::Schema::Loader::Manual::UpgradingFromV4(3)"
name: "dbix-class-schema-loader-manual-upgradingfromv4"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-manual-upgradingfromv4/"
description: "DBIx::Class::Schema::Loader::Manual::UpgradingFromV4 – Important Information Related to Upgrading from Version 0.04006"
---

<p>DBIx::Class::Schema::Loader::Manual::UpgradingFromV4 – Important Information Related to Upgrading from Version 0.04006</p> <h2>What Changed</h2>
<ul> <li>add_column <p>The new Loader detects much more information about columns and sets flags like &quot;is_auto_increment&quot; that it didn't set before.</p> </li> <li>RelBuilder <p>The new RelBuilder will give you nicer accessor names for relationships, so you will no longer have conflicts between a foreign key column and the relationship accessor itself (if the FK is named &quot;_id&quot;.)</p> <p>It will also more correctly infer the relationship type, e.g. some relationships that were previously detected as a &quot;has_many&quot; will now be a &quot;might_have&quot; (when it detects a unique constraint on the foreign key column.)</p> <p>Also &quot;cascade_delete&quot; and &quot;cascade_copy&quot; are turned off for by default for &quot;has_many&quot; and &quot;might_have&quot; relationships, while &quot;belongs_to&quot; relationships are created with &quot;on_delete =&gt; 'CASCADE'&quot; and &quot;on_update =&gt; 'CASCADE'&quot; by default. This is overridable via relationship_attrs.</p> </li> <li>moniker_map <p>Table names are now singularized when determining the &quot;Result&quot; class names. So the table &quot;user_roles&quot; would have become &quot;UserRoles&quot; in 0.04006 but now becomes &quot;UserRole&quot; instead.</p> </li> <li>use_namespaces <p>Now defaults to on. See &quot;use_namespaces&quot; in DBIx::Class::Schema::Loader::Base and &quot;load_namespaces&quot; in DBIx::Class::Schema.</p> </li> <li>Support for more databases <p>We now support Microsoft SQL Server and Sybase, and there are also many improvements to the other backends.</p> </li>
</ul> <h2>Backward Compatibility</h2>
<p>In backward compatibility mode, the Loader will use the old relationship names and types, will not singularize monikers for tables, and &quot;use_namespaces&quot; will be off.</p>
<p>To control this behavior see &quot;naming&quot; in DBIx::Class::Schema::Loader::Base and &quot;use_namespaces&quot; in DBIx::Class::Schema::Loader::Base.</p> <h3>Static Schemas</h3>
<p>When reading a &quot;Schema.pm&quot; from a static schema generated with an 0.04 version of Loader, backward compatibility mode will default to on, unless overridden with the &quot;naming&quot; and/or &quot;use_namespaces&quot; attributes.</p> <h3>Dynamic Schemas</h3>
<p>Dynamic schemas will always by default use 0.04006 mode and have &quot;use_namespaces&quot; off.</p>
<p>To upgrade a dynamic schema, set the &quot;naming&quot; and &quot;use_namespaces&quot; attributes (which is proxied to the loader) in your &quot;Schema.pm&quot;:</p>

<pre>    __PACKAGE__-&gt;naming('current');
    __PACKAGE__-&gt;use_namespaces(1);
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
