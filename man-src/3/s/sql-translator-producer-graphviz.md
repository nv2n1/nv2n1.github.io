---
title: "SQL::Translator::Producer::GraphViz(3)"
name: "sql-translator-producer-graphviz"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-graphviz/"
description: "SQL::Translator::Producer::GraphViz – GraphViz producer for SQL::Translator"
---

<p>SQL::Translator::Producer::GraphViz – GraphViz producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $trans = SQL::Translator-&gt;new(
      from =&gt; 'MySQL',            # or your db of choice
      to   =&gt; 'GraphViz',
      producer_args =&gt; {
          out_file         =&gt; 'schema.png',
          bgcolor          =&gt; 'lightgoldenrodyellow',
          show_constraints =&gt; 1,
          show_datatypes   =&gt; 1,
          show_sizes       =&gt; 1
      }
  ) or die SQL::Translator-&gt;error;
  $trans-&gt;translate or die $trans-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Creates a graph of a schema using the amazing graphviz (see http://www.graphviz.org/) application (via the GraphViz module). It's nifty--you should try it!</p> <h2>PRODUCER ARGS</h2>
<p>All GraphViz constructor attributes are accepted and passed through to &quot;new&quot; in GraphViz. The following defaults are assumed for some attributes:</p>

<pre>  layout =&gt; 'dot',
  overlap =&gt; 'false',
  node =&gt; {
    shape =&gt; 'record',
    style =&gt; 'filled',
    fillcolor =&gt; 'white',
  },
  # in inches
  width =&gt; 8.5,
  height =&gt; 11,
</pre>
<p>See the documentation of &quot;new&quot; in GraphViz for more info on these and other attributes.</p>
<p>In addition this producer accepts the following arguments:</p>
<ul> <li>skip_tables <p>An arrayref or a comma-separated list of table names that should be skipped. Note that a skipped table node may still appear if another table has foreign key constraints pointing to the skipped table. If this happens no table field/index information will be included.</p> </li> <li>skip_tables_like <p>An arrayref or a comma-separated list of regular expressions matching table names that should be skipped.</p> </li> <li>cluster <p>Clustering of tables allows you to group and box tables according to function or domain or whatever criteria you choose. The syntax for clustering tables is:</p>  <pre>  cluster =&gt; 'cluster1=table1,table2;cluster2=table3,table4'
    </pre> <p>Or pass it as an arrayref like so:</p>  <pre>  cluster =&gt; [ 'cluster1=table1,table2', 'cluster2=table3,table4' ]
    </pre> <p>Or like so:</p>  <pre>  cluster =&gt; [
    { name =&gt; 'cluster1', tables =&gt; [ 'table1', 'table2' ] },
    { name =&gt; 'cluster2', tables =&gt; [ 'table3', 'table4' ] },
  ]
    </pre> </li> <li>out_file <p>The name of the file where the resulting GraphViz output will be written. Alternatively an open filehandle can be supplied. If undefined (the default) - the result is returned as a string.</p> </li> <li>output_type (DEFAULT: 'png') <p>This determines which output method will be invoked to generate the graph: &quot;png&quot; translates to &quot;as_png&quot;, &quot;ps&quot; to &quot;as_ps&quot; and so on.</p> </li> <li>fontname <p>This sets the global font name (or full path to font file) for node, edge, and graph labels</p> </li> <li>fontsize <p>This sets the global font size for node and edge labels (note that arbitrarily large sizes may be ignored due to page size or graph size constraints)</p> </li> <li>show_fields (DEFAULT: true) <p>If set to a true value, the names of the columns in a table will be displayed in each table's node</p> </li> <li>show_fk_only <p>If set to a true value, only columns which are foreign keys will be displayed in each table's node</p> </li> <li>show_datatypes <p>If set to a true value, the datatype of each column will be displayed next to each column's name; this option will have no effect if the value of &quot;show_fields&quot; is set to false</p> </li> <li>friendly_ints <p>If set to a true value, each integer type field will be displayed as a tinyint, smallint, integer or bigint depending on the field's associated size parameter. This only applies for the &quot;integer&quot; type (and not the &quot;int&quot; type, which is always assumed to be a 32-bit integer); this option will have no effect if the value of &quot;show_fields&quot; is set to false</p> </li> <li>friendly_ints_extended <p>If set to a true value, the friendly ints displayed will take into account the non-standard types, 'tinyint' and 'mediumint' (which, as far as I am aware, is only implemented in MySQL)</p> </li> <li>show_sizes <p>If set to a true value, the size (in bytes) of each CHAR and VARCHAR column will be displayed in parentheses next to the column's name; this option will have no effect if the value of &quot;show_fields&quot; is set to false</p> </li> <li>show_constraints <p>If set to a true value, a field's constraints (i.e., its primary-key-ness, its foreign-key-ness and/or its uniqueness) will appear as a comma-separated list in brackets next to the field's name; this option will have no effect if the value of &quot;show_fields&quot; is set to false</p> </li> <li>show_indexes <p>If set to a true value, each record will also show the indexes set on each table. It describes the index types along with which columns are included in the index.</p> </li> <li>show_index_names (DEFAULT: true) <p>If &quot;show_indexes&quot; is set to a true value, then the value of this parameter determines whether or not to print names of indexes. if &quot;show_index_names&quot; is false, then a list of indexed columns will appear below the field list. Otherwise, it will be a list prefixed with the name of each index.</p> </li> <li>natural_join <p>If set to a true value, &quot;make_natural_joins&quot; in SQL::Translator::Schema will be called before generating the graph.</p> </li> <li>join_pk_only <p>The value of this option will be passed as the value of the like-named argument to &quot;make_natural_joins&quot; in SQL::Translator::Schema; implies &quot;natural_join =&gt; 1&quot;</p> </li> <li>skip_fields <p>The value of this option will be passed as the value of the like-named argument to &quot;make_natural_joins&quot; in SQL::Translator::Schema; implies &quot;natural_join =&gt; 1&quot;</p> </li>
</ul> <h3>DEPRECATED ARGS</h3>
<ul> <li>node_shape <p>Deprecated, use node =&gt; { shape =&gt; ... } instead</p> </li> <li>add_color <p>Deprecated, use bgcolor =&gt; 'lightgoldenrodyellow' instead</p> <p>If set to a true value, the graphic will have a background color of 'lightgoldenrodyellow'; otherwise the default white background will be used</p> </li> <li>nodeattrs <p>Deprecated, use node =&gt; { ... } instead</p> </li> <li>edgeattrs <p>Deprecated, use edge =&gt; { ... } instead</p> </li> <li>graphattrs <p>Deprecated, use graph =&gt; { ... } instead</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;</p>
<p>Jonathan Yu &lt;frequency@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, GraphViz</p>
