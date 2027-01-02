---
title: "DBIx::Class::Manual::ResultClass(3)"
name: "dbix-class-manual-resultclass"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-resultclass/"
description: "DBIx::Class::Manual::ResultClass – Representing a single result (row) from a DB query"
---

<p>DBIx::Class::Manual::ResultClass – Representing a single result (row) from a DB query</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Schema::Result::Track;
  use parent 'DBIx::Class::Core';
  __PACKAGE__-&gt;table('tracks');
  __PACKAGE__-&gt;add_columns({
    id =&gt; {
      data_type =&gt; 'int',
      is_auto_increment =&gt; 1,
    },
    cd_id =&gt; {
      data_type =&gt; 'int',
    },
    title =&gt; {
      data_type =&gt; 'varchar',
      size =&gt; 50,
    },
    rank =&gt; {
      data_type =&gt; 'int',
      is_nullable =&gt; 1,
    },
  });
  __PACKAGE__-&gt;set_primary_key('id');
  __PACKAGE__-&gt;add_unique_constraint(u_title =&gt; ['cd_id', 'title']);</code></pre><h2>DESCRIPTION</h2>
<p>In DBIx::Class, a user normally receives query results as instances of a certain &quot;Result Class&quot;, depending on the main query source. Besides being the primary &quot;toolset&quot; for interaction with your data, a &quot;Result Class&quot; also serves to establish source metadata, which is then used during initialization of your DBIx::Class::Schema instance.</p>
<p>Because of these multiple seemingly conflicting purposes, it is hard to aggregate the documentation of various methods available on a typical &quot;Result Class&quot;. This document serves as a general overview of &quot;Result Class&quot; declaration best practices, and offers an index of the available methods (and the Components/Roles which provide them).</p> <h2>INHERITED METHODS</h2>
<dl> 
<dt>DBIx::Class::Relationship</dt> 
<dd>has_many, has_one, might_have, belongs_to, many_to_many</dd> 
<dt>DBIx::Class::Relationship::Base</dt> 
<dd>register_relationship, count_related, create_related, delete_related, find_or_create_related, find_or_new_related, find_related, new_related, related_resultset, search_related, search_related_rs, set_from_related, update_from_related, update_or_create_related</dd> 
<dt>DBIx::Class::InflateColumn</dt> 
<dd>get_inflated_column, inflate_column, set_inflated_column, store_inflated_column</dd> 
<dt>DBIx::Class::PK</dt> 
<dd>ID, id, ident_condition</dd> 
<dt>DBIx::Class::Row</dt> 
<dd>delete, update, copy, discard_changes, get_column, get_columns, get_dirty_columns, get_from_storage, get_inflated_columns, has_column_loaded, in_storage, inflate_result, insert, insert_or_update, is_changed, is_column_changed, make_column_dirty, new, register_column, result_source, set_column, set_columns, set_inflated_columns, store_column, throw_exception, update_or_insert</dd> 
<dt>DBIx::Class::ResultSourceProxy::Table</dt> 
<dd>table, table_class</dd> 
<dt>DBIx::Class::ResultSource</dt> 
<dd>add_column, add_columns, add_relationship, add_unique_constraint, add_unique_constraints, column_info, column_info_from_storage, columns, columns_info, has_column, has_relationship, primary_columns, relationship_info, relationships, remove_column, remove_columns, result_class, resultset_attributes, resultset_class, sequence, set_primary_key, source_info, source_name, unique_constraint_columns, unique_constraint_names, unique_constraints</dd>
</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
