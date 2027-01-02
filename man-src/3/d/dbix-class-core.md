---
title: "DBIx::Class::Core(3)"
name: "dbix-class-core"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-core/"
description: "DBIx::Class::Core – Core set of DBIx::Class modules"
---

<p>DBIx::Class::Core – Core set of DBIx::Class modules</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your result (table) classes
  use base 'DBIx::Class::Core';</code></pre><h2>DESCRIPTION</h2>
<p>This class just inherits from the various modules that make up the DBIx::Class core features. You almost certainly want these.</p>
<p>The core modules currently are:</p>
<dl> 
<dt>DBIx::Class::InflateColumn</dt> 
 
<dt>DBIx::Class::Relationship (See also DBIx::Class::Relationship::Base)</dt> 
 
<dt>DBIx::Class::PK::Auto</dt> 
 
<dt>DBIx::Class::PK</dt> 
 
<dt>DBIx::Class::Row</dt> 
 
<dt>DBIx::Class::ResultSourceProxy::Table (See also DBIx::Class::ResultSource)</dt> 

</dl>
<p>A better overview of the methods found in a Result class can be found in DBIx::Class::Manual::ResultClass.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
