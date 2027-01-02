---
title: "SQL::Translator::Filter::Globals(3)"
name: "sql-translator-filter-globals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-filter-globals/"
description: "SQL::Translator::Filter::Globals – Add global fields and indices to all tables."
---

<p>SQL::Translator::Filter::Globals – Add global fields and indices to all tables.</p> <h2>SYNOPSIS</h2>
<pre><code>  # e.g. Add timestamp field to all tables.
  use SQL::Translator;
  my $sqlt = SQL::Translator-&gt;new(
      from =&gt; 'MySQL',
      to   =&gt; 'MySQL',
      filters =&gt; [
        Globals =&gt; {
            fields =&gt; [
                {
                    name =&gt; 'modified'
                    data_type =&gt; 'TIMESTAMP'
                }
            ],
            indices =&gt; [
                {
                    fields =&gt; 'modifed',
                },
            ]
            constraints =&gt; [
                {
                }
            ]
        },
      ],
  ) || die "SQLFairy error : ".SQL::Translator-&gt;error;
  my $sql = $sqlt-&gt;translate || die "SQLFairy error : ".$sqlt-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Adds global fields, indices and constraints to all tables in the schema. The globals to add can either be defined in the filter args or using a _GLOBAL_ table (see below).</p>
<p>If a table already contains a field with the same name as a global then it is skipped for that table.</p> <h3>The _GLOBAL_ Table</h3>
<p>An alternative to using the args is to add a table called &quot;_GLOBAL_&quot; to the schema and then just use the filter. Any fields and indices defined on this table will be added to all the tables in the schema and the _GLOBAL_ table removed.</p>
<p>The name of the global can be changed using a &quot;global_table&quot; arg to the filter.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), SQL::Translator</p> <h2>BUGS</h2>
<p>Will generate duplicate indices if an index already exists on a table the same as one added globally.</p>
<p>Will generate duplicate constraints if a constraint already exists on a table the same as one added globally.</p> <h2>TODO</h2>
<p>Some extra data values that can be used to control the global addition. e.g. 'skip_global'.</p> <h2>AUTHOR</h2>
<p>Mark Addison &lt;grommit@users.sourceforge.net&gt;</p>
