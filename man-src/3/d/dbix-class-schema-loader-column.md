---
title: "DBIx::Class::Schema::Loader::Column(3)"
name: "dbix-class-schema-loader-column"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-column/"
description: "DBIx::Class::Schema::Loader::Column – Class for Columns in DBIx::Class::Schema::Loader"
---

<p>DBIx::Class::Schema::Loader::Column – Class for Columns in DBIx::Class::Schema::Loader</p> <h2>DESCRIPTION</h2>
<p>Used for representing columns in &quot;col_accessor_map&quot; in DBIx::Class::Schema::Loader::Base.</p>
<p>Stringifies to &quot;name&quot;, and arrayrefifies to the name_parts of &quot;table&quot; plus &quot;name&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor. Takes &quot;table&quot; and &quot;name&quot; key-value parameters.</p> <h3>table</h3>
<p>The &quot;DBIx::Class::Schema::Loader::Table&quot; object this column belongs to. Required parameter for &quot;new&quot;</p> <h3>name</h3>
<p>The name of the column. Required parameter for &quot;new&quot;.</p>
