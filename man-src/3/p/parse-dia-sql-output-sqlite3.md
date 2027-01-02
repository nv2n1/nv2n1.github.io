---
title: "Parse::Dia::SQL::Output::SQLite3(3)"
name: "parse-dia-sql-output-sqlite3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output-sqlite3/"
description: "Parse::Dia::SQL::Output::SQLite3 – Create SQL for SQLite version 3."
---

<p>Parse::Dia::SQL::Output::SQLite3 – Create SQL for SQLite version 3.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL;
    my $dia = Parse::Dia::SQL-&gt;new(file =&gt; 'foo.dia', db =&gt; 'sqlite3');
    print $dia-&gt;get_sql();</code></pre><h2>DESCRIPTION</h2>
<p>This sub-class creates SQL for the SQLite database version 3.</p> <h3>new</h3>
<p>The constructor.</p>
<p>Object names in SQLite have no inherent limit. 60 has been arbitrarily chosen.</p> <h3>_get_create_table_sql</h3>
<p>Generate create table statement for a single table using SQLite syntax:</p>
<p>Includes class comments before the table definition.</p>
<p>Includes autoupdate triggers based on the class comment.</p>
<p><i>autoupdate triggers</i></p>
<p>If the class comment includes a line like:</p>
<p>&lt;autoupdate:<i>foo</i>/&gt;</p>
<p>Then an 'after update' trigger is generated for this table which executes the statement <i>foo</i> for the updated row.</p>
<p>Examples of use include tracking record modification dates (&quot;&lt;autoupdate:dtModified=datetime('now')/&quot;&gt;) or deriving a value from another field (&quot;&lt;autoupdate:sSoundex=soundex(sName)/&quot;&gt;)</p> <h3>get_schema_drop</h3>
<p>Generate drop table statements for all tables using SQLite syntax:</p>

<pre>  drop table {foo} if exists
</pre> <h3>get_view_drop</h3>
<p>Generate drop view statements for all tables using SQLite syntax:</p>

<pre>  drop view {foo} if exists
</pre> <h3>_get_fk_drop</h3>
<p>Drop foreign key enforcement triggers using SQLite syntax:</p>

<pre>  drop trigger {foo} if exists
</pre>
<p>The automatically generated foreign key enforcement triggers are:</p>
<p>See &quot;_get_create_association_sql&quot; for more details.</p>
<dl> 
<dt><i>constraint_name</i>_bi_tr</dt> 
 
<dt><i>constraint_name</i>_bu_tr</dt> 
 
<dt><i>constraint_name</i>_buparent_tr</dt> 
 
<dt><i>constraint_name</i>_bdparent_tr</dt> 

</dl> <h3>_get_drop_index_sql</h3>
<p>drop index statement using SQLite syntax:</p>

<pre>  drop index {foo} if exists
</pre> <h3>get_permissions_create</h3>
<p>SQLite doesn't support permissions, so suppress this output.</p> <h3>get_permissions_drop</h3>
<p>SQLite doesn't support permissions, so suppress this output.</p> <h3>_get_create_association_sql</h3>
<p>Create the foreign key enforcement triggers using SQLite syntax:</p>

<pre>  create trigger {fkname}[_bi_tr|_bu_tr|_bdparent_tr|_buparent_tr]
</pre>
<p>Because SQLite doesn't natively enforce foreign key constraints (see &lt;http://www.sqlite.org/omitted.html&gt;), we use triggers to emulate this behaviour.</p>
<p>The trigger names are the default contraint name (something like <i>child_table</i>_fk_<i>child_fkcolumn</i>) with suffixes described below.</p>
<dl> 
<dt><i>{constraint_name}</i> is the name of the association, either specified or generated.</dt> 
 
<dt><i>{child_table}</i> is the name of the dependent or child table.</dt> 
 
<dt><i>{child_fkcolumn}</i> is the field in the dependent table that hold the foreign key.</dt> 
 
<dt><i>{parent_table}</i> is the name of the parent table.</dt> 
 
<dt><i>{parent_key}</i> is the key field of the parent table.</dt> 

</dl>
<p><i>Before insert - Dependent Table</i></p>
<p><i>constraint_name</i>_bi_tr</p>
<p>Before insert on the child table require that the parent key exists.</p>

<pre>  create trigger {constraint_name}_bi_tr before insert on {child_table}
    for each row 
      begin 
        select 
          raise(abort, 'insert on table {child_table} violates foreign key constraint {constraint_name}')
          where new.{child_fkcolumn} is not null and (select {parent_key} from {parent_table} where {parent_key}=new.{child_fkcolumn}) is null;
      end;
</pre>
<p><i>Before update - Dependent Table</i></p>
<p><i>constraint_name</i>_bu_tr</p>
<p>Before update on the child table require that the parent key exists.</p>

<pre>  create trigger {constraint_name}_bu_tr before update on {table_name} 
    for each row 
      begin 
        select raise(abort, 'update on table {child_table} violates foreign key constraint {constraint_name}') 
        where new.{child_fkcolumn} is not null and (select {parent_key} from {parent_table} where {parent_key}=new.{child_fkcolumn}) is null;
      end;
</pre>
<p><i>Before update - Parent Table</i></p>
<p><i>constraint_name</i>_buparent_tr</p>
<p>Before update on the primary key of the parent table ensure that there are no dependent child records. Note that cascading updates <b>don't work</b>.</p>

<pre>  create trigger {constraint_name}_buparent_tr before update on {parent_table}
    for each row when new.{parent_key} &lt;&gt; old.{parent_key}
      begin 
        select raise(abort, 'update on table {parent_table} violates foreign key constraint {constraint_name} on {child_table}') 
        where (select {child_fkcolumn} from {child_table} where {child_fkcolumn}=old.{parent_key}) is not null;
      end;
</pre>
<p><i>Before delete - Parent Table</i></p>
<p><i>constraint_name</i>_bdparent_tr</p>
<p>The default behaviour can be modified through the contraint (in the multiplicity field) of the association.</p>
<p>Default (On Delete Restrict)</p>
<p>Before delete on the parent table ensure that there are no dependent child records.</p>

<pre>  create trigger {constraint_name}_bdparent_tr before delete on {parent_table}
    for each row 
      begin 
        select raise(abort, 'delete on table {parent_table} violates foreign key constraint {constraint_name} on {child_table}') 
        where (select {child_fkcolumn} from {child_table} where {child_fkcolumn}=old.{parent_key}) is not null;
      end;
</pre>
<p>On Delete Cascade</p>
<p>Before delete on the parent table delete all dependent child records.</p>

<pre>  create trigger {constraint_name}_bdparent_tr before delete on {parent_table} 
    for each row 
      begin 
        delete from {child_table} where {child_table}.{child_fkcolumn}=old.{parent_key};
      end;
</pre>
<p>On Delete Set Null</p>
<p>Before delete on the parent table set the foreign key field(s) in all dependent child records to NULL.</p>

<pre>  create trigger {constraint_name}_bdparent_tr before delete on {parent_table} 
    for each row 
      begin 
        update {child_table} set {child_table}.{child_fkcolumn}=null where {child_table}.{child_fkcolumn}=old.{parent_key};
      end;
</pre> <h2>TODO</h2>
<p>Things that might get added in future versions:</p>
<p><i>Mandatory constraints</i></p>
<p>The current foreign key triggers allow NULL in the child table. This might use a keyword in the multiplicity field (perhaps 'required') or could check the 'not null' state of the child fkcolumn.</p>
<p><i>Views</i></p>
<p>Views haven't been tested. They might already work, but who knows...</p>
<p><i>Other stuff</i></p>
<p>Bugs etc</p>
