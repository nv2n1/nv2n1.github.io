---
title: "UR::DataSource::Meta(3)"
name: "ur-datasource-meta"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-meta/"
description: "UR::DataSource::Meta – Data source for the MetaDB"
---

<p>UR::DataSource::Meta – Data source for the MetaDB</p> <h2>SYNOPSIS</h2>
<pre><code>  my $meta_table = UR::DataSource::RDBMS::Table-&gt;get(
                       table_name =&gt; 'DD_TABLE'
                       namespace =&gt; 'UR',
                   );
  my @myapp_tables = UR::DataSource::RDBMS::Table-&gt;get(
                       namespace =&gt; 'MyApp',
                   );</code></pre><h2>DESCRIPTION</h2>
<p>UR::DataSource::Meta a datasource that contains all table/column meta data for the UR namespace itself. Essentially the schema schema.</p> <h2>INHERITANCE</h2>
<p>UR::DataSource::Meta is a subclass of UR::DataSource::SQLite</p> <h2><b>get()</b> required parameters</h2>
<p>&quot;namespace&quot; or &quot;data_source&quot; are required parameters when calling get() on any MetaDB-sourced object types.</p>
