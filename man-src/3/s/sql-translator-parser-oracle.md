---
title: "SQL::Translator::Parser::Oracle(3)"
name: "sql-translator-parser-oracle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-oracle/"
description: "SQL::Translator::Parser::Oracle – parser for Oracle"
---

<p>SQL::Translator::Parser::Oracle – parser for Oracle</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  use SQL::Translator::Parser::Oracle;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;parser("SQL::Translator::Parser::Oracle");</code></pre><h2>DESCRIPTION</h2>
<p>From http://www.ss64.com/ora/table_c.html:</p>

<pre> CREATE [GLOBAL TEMPORARY] TABLE [schema.]table (tbl_defs,...)
     [ON COMMIT {DELETE|PRESERVE} ROWS]
         [storage_options | CLUSTER cluster_name (col1, col2,... )
            | ORGANIZATION {HEAP [storage_options]
            | INDEX idx_organized_tbl_clause}]
               [LOB_storage_clause][varray_clause][nested_storage_clause]
                   partitioning_options
                      [[NO]CACHE] [[NO]MONITORING] [PARALLEL parallel_clause]
                         [ENABLE enable_clause | DISABLE disable_clause]
                             [AS subquery]
</pre>
<p>tbl_defs: <br/> column datatype [DEFAULT expr] [column_constraint(s)] <br/> table_ref_constraint</p>
<p>storage_options: <br/> PCTFREE int <br/> PCTUSED int <br/> INITTRANS int <br/> MAXTRANS int <br/> STORAGE storage_clause <br/> TABLESPACE tablespace <br/> [LOGGING|NOLOGGING]</p>
<p>idx_organized_tbl_clause: <br/> storage_option(s) [PCTTHRESHOLD int] <br/> [COMPRESS int|NOCOMPRESS] <br/> [ [INCLUDING column_name] OVERFLOW [storage_option(s)] ]</p>
<p>nested_storage_clause: <br/> NESTED TABLE nested_item STORE AS storage_table <br/> [RETURN AS {LOCATOR|VALUE} ]</p>
<p>partitioning_options: <br/> Partition_clause {ENABLE|DISABLE} ROW MOVEMENT</p>
<p>Column Constraints (http://www.ss64.com/ora/clause_constraint_col.html)</p>

<pre>   CONSTRAINT constrnt_name {UNIQUE|PRIMARY KEY} constrnt_state
   CONSTRAINT constrnt_name CHECK(condition) constrnt_state
   CONSTRAINT constrnt_name [NOT] NULL constrnt_state
   CONSTRAINT constrnt_name REFERENCES [schema.]table[(column)]
      [ON DELETE {CASCADE|SET NULL}] constrnt_state
</pre>
<p>constrnt_state <br/> [[NOT] DEFERRABLE] [INITIALLY {IMMEDIATE|DEFERRED}] <br/> [RELY | NORELY] [USING INDEX using_index_clause] <br/> [ENABLE|DISABLE] [VALIDATE|NOVALIDATE] <br/> [EXCEPTIONS INTO [schema.]table]</p>
<p>Note that probably not all of the above syntax is supported, but the grammar was altered to better handle the syntax created by DDL::Oracle.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, Parse::RecDescent, DDL::Oracle.</p>
