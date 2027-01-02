---
title: "UR::DataSource::RDBMS::Table(3)"
name: "ur-datasource-rdbms-table"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-rdbms-table/"
description: "UR::DataSource::Meta::RDBMS::Table – Object-oriented class for RDBMS table objects."
---

<p>UR::DataSource::Meta::RDBMS::Table – Object-oriented class for RDBMS table objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  $t = UR::DataSource::Meta::RDBMS::Table-&gt;get(
                      data_source =&gt; 'Namespace::DataSource::Name',
                      table_name =&gt; 'MY_TABLE_NAME');
  @c = $t-&gt;column_names;
  @f = $t-&gt;fk_constraint_names;</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class represent a table in a database. They are primarily used by the class updating logic in the command line tool &quot;ur update classes&quot;, but can be retrieved and used in any application. Their instances come from from the MetaDB (UR::DataSource::Meta) which is partitioned and has one physical database per Namespace.</p> <h3>Related Metadata Methods</h3>
<dl> 
<dt>@col_objs = $t-&gt;<b>columns()</b>;</dt> 
 
<dt>@col_names = $t-&gt;<b>column_names()</b>;</dt> 
 
<dt>@fk_objs = $t-&gt;<b>fk_constraints()</b>;</dt> 
 
<dt>@fk_names = $t-&gt;<b>fk_constraint_names()</b>;</dt> 
 
<dt>@ref_fk_objs = $t-&gt;<b>ref_fk_constraints()</b>;</dt> 
 
<dt>@ref_fk_names = $t-&gt;<b>ref_fk_constraint_names()</b>;</dt> 
 
<dt>@pk_objs = $t-&gt;<b>primary_key_constraint_columns()</b>;</dt> 
 
<dt>@pk_col_names = $t-&gt;<b>primary_key_constraint_column_names()</b>;</dt> 
 
<dt>@bi_objs = $t-&gt;<b>bitmap_indexes()</b>;</dt> 
 
<dt>@bi_names = $t-&gt;<b>bitmap_index_names()</b>;</dt> 
<dd>Return related metadata objects (or names) for the given table object.</dd>
</dl>
