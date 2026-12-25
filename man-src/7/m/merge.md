---
title: "MERGE(7)"
name: "merge"
section: "7"
letter: "m"
url: "/docs/linux/man/7-merge/"
description: "merge – conditionally insert, update, or delete rows of a table"
---

<p>MERGE – conditionally insert, update, or delete rows of a table</p> <h2>SYNOPSIS</h2>
<pre><code>[ WITH with_query [, ...] ]
MERGE INTO [ ONLY ] target_table_name [ * ] [ [ AS ] target_alias ]
    USING data_source ON join_condition
    when_clause [...]
    [ RETURNING [ WITH ( { OLD | NEW } AS output_alias [, ...] ) ]
                { * | output_expression [ [ AS ] output_name ] } [, ...] ]
where data_source is:
    { [ ONLY ] source_table_name [ * ] | ( source_query ) } [ [ AS ] source_alias ]
and when_clause is:
    { WHEN MATCHED [ AND condition ] THEN { merge_update | merge_delete | DO NOTHING } |
      WHEN NOT MATCHED BY SOURCE [ AND condition ] THEN { merge_update | merge_delete | DO NOTHING } |
      WHEN NOT MATCHED [ BY TARGET ] [ AND condition ] THEN { merge_insert | DO NOTHING } }
and merge_insert is:
    INSERT [( column_name [, ...] )]
        [ OVERRIDING { SYSTEM | USER } VALUE ]
        { VALUES ( { expression | DEFAULT } [, ...] ) | DEFAULT VALUES }
and merge_update is:
    UPDATE SET { column_name = { expression | DEFAULT } |
                 ( column_name [, ...] ) = [ ROW ] ( { expression | DEFAULT } [, ...] ) |
                 ( column_name [, ...] ) = ( sub-SELECT )
               } [, ...]
and merge_delete is:
    DELETE</code></pre><h2>DESCRIPTION</h2>
<p><b>MERGE</b> performs actions that modify rows in the target table identified as <i>target_table_name</i>, using the <i>data_source</i>. <b>MERGE</b> provides a single SQL statement that can conditionally <b>INSERT</b>, <b>UPDATE</b> or <b>DELETE</b> rows, a task that would otherwise require multiple procedural language statements.</p>
<p>First, the <b>MERGE</b> command performs a join from <i>data_source</i> to the target table producing zero or more candidate change rows. For each candidate change row, the status of MATCHED, NOT MATCHED BY SOURCE, or NOT MATCHED [BY TARGET] is set just once, after which WHEN clauses are evaluated in the order specified. For each candidate change row, the first clause to evaluate as true is executed. No more than one WHEN clause is executed for any candidate change row.</p>
<p><b>MERGE</b> actions have the same effect as regular <b>UPDATE</b>, <b>INSERT</b>, or <b>DELETE</b> commands of the same names. The syntax of those commands is different, notably that there is no WHERE clause and no table name is specified. All actions refer to the target table, though modifications to other tables may be made using triggers.</p>
<p>When DO NOTHING is specified, the source row is skipped. Since actions are evaluated in their specified order, DO NOTHING can be handy to skip non-interesting source rows before more fine-grained handling.</p>
<p>The optional RETURNING clause causes <b>MERGE</b> to compute and return value(s) based on each row inserted, updated, or deleted. Any expression using the source or target table's columns, or the <b>merge_action()</b> function can be computed. By default, when an <b>INSERT</b> or <b>UPDATE</b> action is performed, the new values of the target table's columns are used, and when a <b>DELETE</b> is performed, the old values of the target table's columns are used, but it is also possible to explicitly request old and new values. The syntax of the RETURNING list is identical to that of the output list of <b>SELECT</b>.</p>
<p>There is no separate MERGE privilege. If you specify an update action, you must have the UPDATE privilege on the column(s) of the target table that are referred to in the SET clause. If you specify an insert action, you must have the INSERT privilege on the target table. If you specify a delete action, you must have the DELETE privilege on the target table. If you specify a DO NOTHING action, you must have the SELECT privilege on at least one column of the target table. You will also need SELECT privilege on any column(s) of the <i>data_source</i> and of the target table referred to in any condition (including join_condition) or expression. Privileges are tested once at statement start and are checked whether or not particular WHEN clauses are executed.</p>
<p><b>MERGE</b> is not supported if the target table is a materialized view, foreign table, or if it has any rules defined on it.</p> <h2>PARAMETERS</h2>
<p><i>with_query</i></p>
<p>The WITH clause allows you to specify one or more subqueries that can be referenced by name in the <b>MERGE</b> query. See Section 7.8 and <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) for details. Note that WITH RECURSIVE is not supported by <b>MERGE</b>.</p>
<p><i>target_table_name</i></p>
<p>The name (optionally schema-qualified) of the target table or view to merge into. If ONLY is specified before a table name, matching rows are updated or deleted in the named table only. If ONLY is not specified, matching rows are also updated or deleted in any tables inheriting from the named table. Optionally, * can be specified after the table name to explicitly indicate that descendant tables are included. The ONLY keyword and * option do not affect insert actions, which always insert into the named table only.</p><p>If <i>target_table_name</i> is a view, it must either be automatically updatable with no INSTEAD OF triggers, or it must have INSTEAD OF triggers for every type of action (INSERT, UPDATE, and DELETE) specified in the WHEN clauses. Views with rules are not supported.</p> <p><i>target_alias</i></p>
<p>A substitute name for the target table. When an alias is provided, it completely hides the actual name of the table. For example, given MERGE INTO foo AS f, the remainder of the <b>MERGE</b> statement must refer to this table as f not foo.</p>
<p><i>source_table_name</i></p>
<p>The name (optionally schema-qualified) of the source table, view, or transition table. If ONLY is specified before the table name, matching rows are included from the named table only. If ONLY is not specified, matching rows are also included from any tables inheriting from the named table. Optionally, * can be specified after the table name to explicitly indicate that descendant tables are included.</p>
<p><i>source_query</i></p>
<p>A query (<b>SELECT</b> statement or <b>VALUES</b> statement) that supplies the rows to be merged into the target table. Refer to the <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) statement or <b><a href="/docs/linux/man/7-values/">VALUES</a></b>(7) statement for a description of the syntax.</p>
<p><i>source_alias</i></p>
<p>A substitute name for the data source. When an alias is provided, it completely hides the actual name of the table or the fact that a query was issued.</p>
<p><i>join_condition</i></p>
<p><i>join_condition</i> is an expression resulting in a value of type boolean (similar to a WHERE clause) that specifies which rows in the <i>data_source</i> match rows in the target table.</p>
<p><br/>
<b>Warning</b>
<br/>
Only columns from the target table that attempt to match <i>data_source</i> rows should appear in <i>join_condition</i>. <i>join_condition</i> subexpressions that only reference the target table's columns can affect which action is taken, often in surprising ways.</p><p>If both WHEN NOT MATCHED BY SOURCE and WHEN NOT MATCHED [BY TARGET] clauses are specified, the <b>MERGE</b> command will perform a FULL join between <i>data_source</i> and the target table. For this to work, at least one <i>join_condition</i> subexpression must use an operator that can support a hash join, or all of the subexpressions must use operators that can support a merge join.</p>
 <p><i>when_clause</i></p>
<p>At least one WHEN clause is required.</p><p>The WHEN clause may specify WHEN MATCHED, WHEN NOT MATCHED BY SOURCE, or WHEN NOT MATCHED [BY TARGET]. Note that the SQL standard only defines WHEN MATCHED and WHEN NOT MATCHED (which is defined to mean no matching target row). WHEN NOT MATCHED BY SOURCE is an extension to the SQL standard, as is the option to append BY TARGET to WHEN NOT MATCHED, to make its meaning more explicit.</p>
<p>If the WHEN clause specifies WHEN MATCHED and the candidate change row matches a row in the <i>data_source</i> to a row in the target table, the WHEN clause is executed if the <i>condition</i> is absent or it evaluates to true.</p>
<p>If the WHEN clause specifies WHEN NOT MATCHED BY SOURCE and the candidate change row represents a row in the target table that does not match a row in the <i>data_source</i>, the WHEN clause is executed if the <i>condition</i> is absent or it evaluates to true.</p>
<p>If the WHEN clause specifies WHEN NOT MATCHED [BY TARGET] and the candidate change row represents a row in the <i>data_source</i> that does not match a row in the target table, the WHEN clause is executed if the <i>condition</i> is absent or it evaluates to true.</p> <p><i>condition</i></p>
<p>An expression that returns a value of type boolean. If this expression for a WHEN clause returns true, then the action for that clause is executed for that row.</p><p>A condition on a WHEN MATCHED clause can refer to columns in both the source and the target relations. A condition on a WHEN NOT MATCHED BY SOURCE clause can only refer to columns from the target relation, since by definition there is no matching source row. A condition on a WHEN NOT MATCHED [BY TARGET] clause can only refer to columns from the source relation, since by definition there is no matching target row. Only the system attributes from the target table are accessible.</p> <p><i>merge_insert</i></p>
<p>The specification of an INSERT action that inserts one row into the target table. The target column names can be listed in any order. If no list of column names is given at all, the default is all the columns of the table in their declared order.</p><p>Each column not present in the explicit or implicit column list will be filled with a default value, either its declared default value or null if there is none.</p>
<p>If the target table is a partitioned table, each row is routed to the appropriate partition and inserted into it. If the target table is a partition, an error will occur if any input row violates the partition constraint.</p>
<p>Column names may not be specified more than once. <b>INSERT</b> actions cannot contain sub-selects.</p>
<p>Only one VALUES clause can be specified. The VALUES clause can only refer to columns from the source relation, since by definition there is no matching target row.</p> <p><i>merge_update</i></p>
<p>The specification of an UPDATE action that updates the current row of the target table. Column names may not be specified more than once.</p><p>Neither a table name nor a WHERE clause are allowed.</p> <p><i>merge_delete</i></p>
<p>Specifies a DELETE action that deletes the current row of the target table. Do not include the table name or any other clauses, as you would normally do with a <b><a href="/docs/linux/man/7-delete/">DELETE</a></b>(7) command.</p>
<p><i>column_name</i></p>
<p>The name of a column in the target table. The column name can be qualified with a subfield name or array subscript, if needed. (Inserting into only some fields of a composite column leaves the other fields null.) Do not include the table's name in the specification of a target column.</p>
<p>OVERRIDING SYSTEM VALUE</p>
<p>Without this clause, it is an error to specify an explicit value (other than DEFAULT) for an identity column defined as GENERATED ALWAYS. This clause overrides that restriction.</p>
<p>OVERRIDING USER VALUE</p>
<p>If this clause is specified, then any values supplied for identity columns defined as GENERATED BY DEFAULT are ignored and the default sequence-generated values are applied.</p>
<p>DEFAULT VALUES</p>
<p>All columns will be filled with their default values. (An OVERRIDING clause is not permitted in this form.)</p>
<p><i>expression</i></p>
<p>An expression to assign to the column. If used in a WHEN MATCHED clause, the expression can use values from the original row in the target table, and values from the <i>data_source</i> row. If used in a WHEN NOT MATCHED BY SOURCE clause, the expression can only use values from the original row in the target table. If used in a WHEN NOT MATCHED [BY TARGET] clause, the expression can only use values from the <i>data_source</i> row.</p>
<p>DEFAULT</p>
<p>Set the column to its default value (which will be NULL if no specific default expression has been assigned to it).</p>
<p><i>sub-SELECT</i></p>
<p>A SELECT sub-query that produces as many output columns as are listed in the parenthesized column list preceding it. The sub-query must yield no more than one row when executed. If it yields one row, its column values are assigned to the target columns; if it yields no rows, NULL values are assigned to the target columns. If used in a WHEN MATCHED clause, the sub-query can refer to values from the original row in the target table, and values from the <i>data_source</i> row. If used in a WHEN NOT MATCHED BY SOURCE clause, the sub-query can only refer to values from the original row in the target table.</p>
<p><i>output_alias</i></p>
<p>An optional substitute name for OLD or NEW rows in the RETURNING list.</p><p>By default, old values from the target table can be returned by writing OLD.<i>column_name</i> or OLD.*, and new values can be returned by writing NEW.<i>column_name</i> or NEW.*. When an alias is provided, these names are hidden and the old or new rows must be referred to using the alias. For example RETURNING WITH (OLD AS o, NEW AS n) o.*, n.*.</p> <p><i>output_expression</i></p>
<p>An expression to be computed and returned by the <b>MERGE</b> command after each row is changed (whether inserted, updated, or deleted). The expression can use any columns of the source or target tables, or the <b>merge_action()</b> function to return additional information about the action executed.</p><p>Writing * will return all columns from the source table, followed by all columns from the target table. Often this will lead to a lot of duplication, since it is common for the source and target tables to have a lot of the same columns. This can be avoided by qualifying the * with the name or alias of the source or target table.</p>
<p>A column name or * may also be qualified using OLD or NEW, or the corresponding <i>output_alias</i> for OLD or NEW, to cause old or new values from the target table to be returned. An unqualified column name from the target table, or a column name or * qualified using the target table name or alias will return new values for INSERT and UPDATE actions, and old values for DELETE actions.</p> <p><i>output_name</i></p>
<p>A name to use for a returned column.</p> <h2>OUTPUTS</h2>
<p>On successful completion, a <b>MERGE</b> command returns a command tag of the form</p>
 <pre>MERGE <i>total_count</i></pre> <p>The <i>total_count</i> is the total number of rows changed (whether inserted, updated, or deleted). If <i>total_count</i> is 0, no rows were changed in any way.</p>
<p>If the <b>MERGE</b> command contains a RETURNING clause, the result will be similar to that of a <b>SELECT</b> statement containing the columns and values defined in the RETURNING list, computed over the row(s) inserted, updated, or deleted by the command.</p> <h2>NOTES</h2>
<p>The following steps take place during the execution of <b>MERGE</b>.</p>

<p>1.Perform any BEFORE STATEMENT triggers for all actions specified, whether or not their WHEN clauses match.</p>

<p>2.Perform a join from source to target table. The resulting query will be optimized normally and will produce a set of candidate change rows. For each candidate change row,</p>
<p>1.Evaluate whether each row is MATCHED, NOT MATCHED BY SOURCE, or NOT MATCHED [BY TARGET].</p>

<p>2.Test each WHEN condition in the order specified until one returns true.</p>

<p>3.When a condition returns true, perform the following actions:</p>
<p>1.Perform any BEFORE ROW triggers that fire for the action's event type.</p>

<p>2.Perform the specified action, invoking any check constraints on the target table.</p>

<p>3.Perform any AFTER ROW triggers that fire for the action's event type.</p>
<p>If the target relation is a view with INSTEAD OF ROW triggers for the action's event type, they are used to perform the action instead.</p> 
<p>3.Perform any AFTER STATEMENT triggers for actions specified, whether or not they actually occur. This is similar to the behavior of an <b>UPDATE</b> statement that modifies no rows.</p>
<p>In summary, statement triggers for an event type (say, <b>INSERT</b>) will be fired whenever we <i>specify</i> an action of that kind. In contrast, row-level triggers will fire only for the specific event type being <i>executed</i>. So a <b>MERGE</b> command might fire statement triggers for both <b>UPDATE</b> and <b>INSERT</b>, even though only <b>UPDATE</b> row triggers were fired.</p>
<p>You should ensure that the join produces at most one candidate change row for each target row. In other words, a target row shouldn't join to more than one data source row. If it does, then only one of the candidate change rows will be used to modify the target row; later attempts to modify the row will cause an error. This can also occur if row triggers make changes to the target table and the rows so modified are then subsequently also modified by <b>MERGE</b>. If the repeated action is an <b>INSERT</b>, this will cause a uniqueness violation, while a repeated <b>UPDATE</b> or <b>DELETE</b> will cause a cardinality violation; the latter behavior is required by the SQL standard. This differs from historical PostgreSQL behavior of joins in <b>UPDATE</b> and <b>DELETE</b> statements where second and subsequent attempts to modify the same row are simply ignored.</p>
<p>If a WHEN clause omits an AND sub-clause, it becomes the final reachable clause of that kind (MATCHED, NOT MATCHED BY SOURCE, or NOT MATCHED [BY TARGET]). If a later WHEN clause of that kind is specified it would be provably unreachable and an error is raised. If no final reachable clause is specified of either kind, it is possible that no action will be taken for a candidate change row.</p>
<p>The order in which rows are generated from the data source is indeterminate by default. A <i>source_query</i> can be used to specify a consistent ordering, if required, which might be needed to avoid deadlocks between concurrent transactions.</p>
<p>When <b>MERGE</b> is run concurrently with other commands that modify the target table, the usual transaction isolation rules apply; see Section 13.2 for an explanation on the behavior at each isolation level. You may also wish to consider using <b>INSERT ... ON CONFLICT</b> as an alternative statement which offers the ability to run an <b>UPDATE</b> if a concurrent <b>INSERT</b> occurs. There are a variety of differences and restrictions between the two statement types and they are not interchangeable.</p> <h2>EXAMPLES</h2>
<p>Perform maintenance on customer_accounts based upon new recent_transactions.</p>
 <pre>MERGE INTO customer_account ca
USING recent_transactions t
ON t.customer_id = ca.customer_id
WHEN MATCHED THEN
  UPDATE SET balance = balance + transaction_value
WHEN NOT MATCHED THEN
  INSERT (customer_id, balance)
  VALUES (t.customer_id, t.transaction_value);</pre> <p>Attempt to insert a new stock item along with the quantity of stock. If the item already exists, instead update the stock count of the existing item. Don't allow entries that have zero stock. Return details of all changes made.</p>
 <pre>MERGE INTO wines w
USING wine_stock_changes s
ON s.winename = w.winename
WHEN NOT MATCHED AND s.stock_delta &gt; 0 THEN
  INSERT VALUES(s.winename, s.stock_delta)
WHEN MATCHED AND w.stock + s.stock_delta &gt; 0 THEN
  UPDATE SET stock = w.stock + s.stock_delta
WHEN MATCHED THEN
  DELETE
RETURNING merge_action(), w.winename, old.stock AS old_stock, new.stock AS new_stock;</pre> <p>The wine_stock_changes table might be, for example, a temporary table recently loaded into the database.</p>
<p>Update wines based on a replacement wine list, inserting rows for any new stock, updating modified stock entries, and deleting any wines not present in the new list.</p>
 <pre>MERGE INTO wines w
USING new_wine_list s
ON s.winename = w.winename
WHEN NOT MATCHED BY TARGET THEN
  INSERT VALUES(s.winename, s.stock)
WHEN MATCHED AND w.stock != s.stock THEN
  UPDATE SET stock = s.stock
WHEN NOT MATCHED BY SOURCE THEN
  DELETE;</pre>  <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard.</p>
<p>The WITH clause, BY SOURCE and BY TARGET qualifiers to WHEN NOT MATCHED, DO NOTHING action, and RETURNING clause are extensions to the SQL standard.</p>
