---
title: "insert(7)"
name: "insert"
section: "7"
letter: "i"
url: "/docs/linux/man/7-insert/"
description: "insert – create new rows in a table"
---

<p>INSERT – create new rows in a table</p> <h2>SYNOPSIS</h2>
<pre><code>[ WITH [ RECURSIVE ] with_query [, ...] ]
INSERT INTO table_name [ AS alias ] [ ( column_name [, ...] ) ]
    [ OVERRIDING { SYSTEM | USER } VALUE ]
    { DEFAULT VALUES | VALUES ( { expression | DEFAULT } [, ...] ) [, ...] | query }
    [ ON CONFLICT [ conflict_target ] conflict_action ]
    [ RETURNING [ WITH ( { OLD | NEW } AS output_alias [, ...] ) ]
                { * | output_expression [ [ AS ] output_name ] } [, ...] ]
where conflict_target can be one of:
    ( { index_column_name | ( index_expression ) } [ COLLATE collation ] [ opclass ] [, ...] ) [ WHERE index_predicate ]
    ON CONSTRAINT constraint_name
and conflict_action is one of:
    DO NOTHING
    DO UPDATE SET { column_name = { expression | DEFAULT } |
                    ( column_name [, ...] ) = [ ROW ] ( { expression | DEFAULT } [, ...] ) |
                    ( column_name [, ...] ) = ( sub-SELECT )
                  } [, ...]
              [ WHERE condition ]</code></pre><h2>DESCRIPTION</h2>
<p><b>INSERT</b> inserts new rows into a table. One can insert one or more rows specified by value expressions, or zero or more rows resulting from a query.</p>
<p>The target column names can be listed in any order. If no list of column names is given at all, the default is all the columns of the table in their declared order; or the first <i>N</i> column names, if there are only <i>N</i> columns supplied by the VALUES clause or <i>query</i>. The values supplied by the VALUES clause or <i>query</i> are associated with the explicit or implicit column list left-to-right.</p>
<p>Each column not present in the explicit or implicit column list will be filled with a default value, either its declared default value or null if there is none.</p>
<p>If the expression for any column is not of the correct data type, automatic type conversion will be attempted.</p>
<p><b>INSERT</b> into tables that lack unique indexes will not be blocked by concurrent activity. Tables with unique indexes might block if concurrent sessions perform actions that lock or modify rows matching the unique index values being inserted; the details are covered in Section 63.5. ON CONFLICT can be used to specify an alternative action to raising a unique constraint or exclusion constraint violation error. (See ON CONFLICT Clause below.)</p>
<p>The optional RETURNING clause causes <b>INSERT</b> to compute and return value(s) based on each row actually inserted (or updated, if an ON CONFLICT DO UPDATE clause was used). This is primarily useful for obtaining values that were supplied by defaults, such as a serial sequence number. However, any expression using the table's columns is allowed. The syntax of the RETURNING list is identical to that of the output list of <b>SELECT</b>. Only rows that were successfully inserted or updated will be returned. For example, if a row was locked but not updated because an ON CONFLICT DO UPDATE ... WHERE clause <i>condition</i> was not satisfied, the row will not be returned.</p>
<p>You must have INSERT privilege on a table in order to insert into it. If ON CONFLICT DO UPDATE is present, UPDATE privilege on the table is also required.</p>
<p>If a column list is specified, you only need INSERT privilege on the listed columns. Similarly, when ON CONFLICT DO UPDATE is specified, you only need UPDATE privilege on the column(s) that are listed to be updated. However, all forms of ON CONFLICT also require SELECT privilege on any column whose values are read. This includes any column mentioned in <i>conflict_target</i> (including columns referred to by the arbiter constraint), and any column mentioned in an ON CONFLICT DO UPDATE <i>expression</i>, or a WHERE clause <i>condition</i>.</p>
<p>Use of the RETURNING clause requires SELECT privilege on all columns mentioned in RETURNING. If you use the <i>query</i> clause to insert rows from a query, you of course need to have SELECT privilege on any table or column used in the query.</p> <h2>PARAMETERS</h2> <h3>Inserting</h3>
<p>This section covers parameters that may be used when only inserting new rows. Parameters <i>exclusively</i> used with the ON CONFLICT clause are described separately.</p>
<p><i>with_query</i></p>
<p>The WITH clause allows you to specify one or more subqueries that can be referenced by name in the <b>INSERT</b> query. See Section 7.8 and <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) for details.</p><p>It is possible for the <i>query</i> (<b>SELECT</b> statement) to also contain a WITH clause. In such a case both sets of <i>with_query</i> can be referenced within the <i>query</i>, but the second one takes precedence since it is more closely nested.</p> <p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of an existing table.</p>
<p><i>alias</i></p>
<p>A substitute name for <i>table_name</i>. When an alias is provided, it completely hides the actual name of the table. This is particularly useful when ON CONFLICT DO UPDATE targets a table named <i>excluded</i>, since that will otherwise be taken as the name of the special table representing the row proposed for insertion.</p>
<p><i>column_name</i></p>
<p>The name of a column in the table named by <i>table_name</i>. The column name can be qualified with a subfield name or array subscript, if needed. (Inserting into only some fields of a composite column leaves the other fields null.) When referencing a column with ON CONFLICT DO UPDATE, do not include the table's name in the specification of a target column. For example, INSERT INTO table_name ... ON CONFLICT DO UPDATE SET table_name.col = 1 is invalid (this follows the general behavior for <b>UPDATE</b>).</p>
<p>OVERRIDING SYSTEM VALUE</p>
<p>If this clause is specified, then any values supplied for identity columns will override the default sequence-generated values.</p><p>For an identity column defined as GENERATED ALWAYS, it is an error to insert an explicit value (other than DEFAULT) without specifying either OVERRIDING SYSTEM VALUE or OVERRIDING USER VALUE. (For an identity column defined as GENERATED BY DEFAULT, OVERRIDING SYSTEM VALUE is the normal behavior and specifying it does nothing, but PostgreSQL allows it as an extension.)</p> <p>OVERRIDING USER VALUE</p>
<p>If this clause is specified, then any values supplied for identity columns are ignored and the default sequence-generated values are applied.</p><p>This clause is useful for example when copying values between tables. Writing INSERT INTO tbl2 OVERRIDING USER VALUE SELECT * FROM tbl1 will copy from tbl1 all columns that are not identity columns in tbl2 while values for the identity columns in tbl2 will be generated by the sequences associated with tbl2.</p> <p>DEFAULT VALUES</p>
<p>All columns will be filled with their default values, as if DEFAULT were explicitly specified for each column. (An OVERRIDING clause is not permitted in this form.)</p>
<p><i>expression</i></p>
<p>An expression or value to assign to the corresponding column.</p>
<p>DEFAULT</p>
<p>The corresponding column will be filled with its default value. An identity column will be filled with a new value generated by the associated sequence. For a generated column, specifying this is permitted but merely specifies the normal behavior of computing the column from its generation expression.</p>
<p><i>query</i></p>
<p>A query (<b>SELECT</b> statement) that supplies the rows to be inserted. Refer to the <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) statement for a description of the syntax.</p>
<p><i>output_alias</i></p>
<p>An optional substitute name for OLD or NEW rows in the RETURNING list.</p><p>By default, old values from the target table can be returned by writing OLD.<i>column_name</i> or OLD.*, and new values can be returned by writing NEW.<i>column_name</i> or NEW.*. When an alias is provided, these names are hidden and the old or new rows must be referred to using the alias. For example RETURNING WITH (OLD AS o, NEW AS n) o.*, n.*.</p> <p><i>output_expression</i></p>
<p>An expression to be computed and returned by the <b>INSERT</b> command after each row is inserted or updated. The expression can use any column names of the table named by <i>table_name</i>. Write * to return all columns of the inserted or updated row(s).</p><p>A column name or * may be qualified using OLD or NEW, or the corresponding <i>output_alias</i> for OLD or NEW, to cause old or new values to be returned. An unqualified column name, or *, or a column name or * qualified using the target table name or alias will return new values.</p>
<p>For a simple <b>INSERT</b>, all old values will be NULL. However, for an <b>INSERT</b> with an ON CONFLICT DO UPDATE clause, the old values may be non-NULL.</p> <p><i>output_name</i></p>
<p>A name to use for a returned column.</p> <h3>ON CONFLICT Clause</h3>
<p>The optional ON CONFLICT clause specifies an alternative action to raising a unique violation or exclusion constraint violation error. For each individual row proposed for insertion, either the insertion proceeds, or, if an <i>arbiter</i> constraint or index specified by <i>conflict_target</i> is violated, the alternative <i>conflict_action</i> is taken. ON CONFLICT DO NOTHING simply avoids inserting a row as its alternative action. ON CONFLICT DO UPDATE updates the existing row that conflicts with the row proposed for insertion as its alternative action.</p>
<p><i>conflict_target</i> can perform <i>unique index inference</i>. When performing inference, it consists of one or more <i>index_column_name</i> columns and/or <i>index_expression</i> expressions, and an optional <i>index_predicate</i>. All <i>table_name</i> unique indexes that, without regard to order, contain exactly the <i>conflict_target</i>-specified columns/expressions are inferred (chosen) as arbiter indexes. If an <i>index_predicate</i> is specified, it must, as a further requirement for inference, satisfy arbiter indexes. Note that this means a non-partial unique index (a unique index without a predicate) will be inferred (and thus used by ON CONFLICT) if such an index satisfying every other criteria is available. If an attempt at inference is unsuccessful, an error is raised.</p>
<p>ON CONFLICT DO UPDATE guarantees an atomic <b>INSERT</b> or <b>UPDATE</b> outcome; provided there is no independent error, one of those two outcomes is guaranteed, even under high concurrency. This is also known as UPSERT — “UPDATE or INSERT”.</p>
<p><i>conflict_target</i></p>
<p>Specifies which conflicts ON CONFLICT takes the alternative action on by choosing arbiter indexes. Either performs <i>unique index inference</i>, or names a constraint explicitly. For ON CONFLICT DO NOTHING, it is optional to specify a <i>conflict_target</i>; when omitted, conflicts with all usable constraints (and unique indexes) are handled. For ON CONFLICT DO UPDATE, a <i>conflict_target</i> <i>must</i> be provided.</p>
<p><i>conflict_action</i></p>
<p><i>conflict_action</i> specifies an alternative ON CONFLICT action. It can be either DO NOTHING, or a DO UPDATE clause specifying the exact details of the UPDATE action to be performed in case of a conflict. The SET and WHERE clauses in ON CONFLICT DO UPDATE have access to the existing row using the table's name (or an alias), and to the row proposed for insertion using the special <i>excluded</i> table. SELECT privilege is required on any column in the target table where corresponding <i>excluded</i> columns are read.</p><p>Note that the effects of all per-row BEFORE INSERT triggers are reflected in <i>excluded</i> values, since those effects may have contributed to the row being excluded from insertion.</p> <p><i>index_column_name</i></p>
<p>The name of a <i>table_name</i> column. Used to infer arbiter indexes. Follows <b>CREATE INDEX</b> format. SELECT privilege on <i>index_column_name</i> is required.</p>
<p><i>index_expression</i></p>
<p>Similar to <i>index_column_name</i>, but used to infer expressions on <i>table_name</i> columns appearing within index definitions (not simple columns). Follows <b>CREATE INDEX</b> format. SELECT privilege on any column appearing within <i>index_expression</i> is required.</p>
<p><i>collation</i></p>
<p>When specified, mandates that corresponding <i>index_column_name</i> or <i>index_expression</i> use a particular collation in order to be matched during inference. Typically this is omitted, as collations usually do not affect whether or not a constraint violation occurs. Follows <b>CREATE INDEX</b> format.</p>
<p><i>opclass</i></p>
<p>When specified, mandates that corresponding <i>index_column_name</i> or <i>index_expression</i> use particular operator class in order to be matched during inference. Typically this is omitted, as the <i>equality</i> semantics are often equivalent across a type's operator classes anyway, or because it's sufficient to trust that the defined unique indexes have the pertinent definition of equality. Follows <b>CREATE INDEX</b> format.</p>
<p><i>index_predicate</i></p>
<p>Used to allow inference of partial unique indexes. Any indexes that satisfy the predicate (which need not actually be partial indexes) can be inferred. Follows <b>CREATE INDEX</b> format. SELECT privilege on any column appearing within <i>index_predicate</i> is required.</p>
<p><i>constraint_name</i></p>
<p>Explicitly specifies an arbiter <i>constraint</i> by name, rather than inferring a constraint or index.</p>
<p><i>condition</i></p>
<p>An expression that returns a value of type boolean. Only rows for which this expression returns true will be updated, although all rows will be locked when the ON CONFLICT DO UPDATE action is taken. Note that <i>condition</i> is evaluated last, after a conflict has been identified as a candidate to update.</p>
<p>Note that exclusion constraints are not supported as arbiters with ON CONFLICT DO UPDATE. In all cases, only NOT DEFERRABLE constraints and unique indexes are supported as arbiters.</p>
<p><b>INSERT</b> with an ON CONFLICT DO UPDATE clause is a “deterministic” statement. This means that the command will not be allowed to affect any single existing row more than once; a cardinality violation error will be raised when this situation arises. Rows proposed for insertion should not duplicate each other in terms of attributes constrained by an arbiter index or constraint.</p>
<p>Note that it is currently not supported for the ON CONFLICT DO UPDATE clause of an <b>INSERT</b> applied to a partitioned table to update the partition key of a conflicting row such that it requires the row be moved to a new partition.</p>

<p><br/>
<b>Tip</b>
</p><p>It is often preferable to use unique index inference rather than naming a constraint directly using ON CONFLICT ON CONSTRAINT <i> constraint_name</i>. Inference will continue to work correctly when the underlying index is replaced by another more or less equivalent index in an overlapping way, for example when using CREATE UNIQUE INDEX ... CONCURRENTLY before dropping the index being replaced.</p>
 
<p><br/>
<b>Warning</b>
</p><p>While <b>CREATE INDEX CONCURRENTLY</b> or <b>REINDEX CONCURRENTLY</b> is running on a unique index, <b>INSERT ... ON CONFLICT</b> statements on the same table may unexpectedly fail with a unique violation.</p>
 <h2>OUTPUTS</h2>
<p>On successful completion, an <b>INSERT</b> command returns a command tag of the form</p>
 <pre>INSERT <i>oid</i> <i>count</i></pre> <p>The <i>count</i> is the number of rows inserted or updated. <i>oid</i> is always 0 (it used to be the OID assigned to the inserted row if <i>count</i> was exactly one and the target table was declared WITH OIDS and 0 otherwise, but creating a table WITH OIDS is not supported anymore).</p>
<p>If the <b>INSERT</b> command contains a RETURNING clause, the result will be similar to that of a <b>SELECT</b> statement containing the columns and values defined in the RETURNING list, computed over the row(s) inserted or updated by the command.</p> <h2>NOTES</h2>
<p>If the specified table is a partitioned table, each row is routed to the appropriate partition and inserted into it. If the specified table is a partition, an error will occur if one of the input rows violates the partition constraint.</p>
<p>You may also wish to consider using <b>MERGE</b>, since that allows mixing <b>INSERT</b>, <b>UPDATE</b>, and <b>DELETE</b> within a single statement. See <b>MERGE</b>(7).</p> <h2>EXAMPLES</h2>
<p>Insert a single row into table films:</p>
 <pre>INSERT INTO films VALUES
    ('UA502', 'Bananas', 105, '1971-07-13', 'Comedy', '82 minutes');</pre> <p>In this example, the len column is omitted and therefore it will have the default value:</p>
 <pre>INSERT INTO films (code, title, did, date_prod, kind)
    VALUES ('T_601', 'Yojimbo', 106, '1961-06-16', 'Drama');</pre> <p>This example uses the DEFAULT clause for the date columns rather than specifying a value:</p>
 <pre>INSERT INTO films VALUES
    ('UA502', 'Bananas', 105, DEFAULT, 'Comedy', '82 minutes');
INSERT INTO films (code, title, did, date_prod, kind)
    VALUES ('T_601', 'Yojimbo', 106, DEFAULT, 'Drama');</pre> <p>To insert a row consisting entirely of default values:</p>
 <pre>INSERT INTO films DEFAULT VALUES;</pre> <p>To insert multiple rows using the multirow <b>VALUES</b> syntax:</p>
 <pre>INSERT INTO films (code, title, did, date_prod, kind) VALUES
    ('B6717', 'Tampopo', 110, '1985-02-10', 'Comedy'),
    ('HG120', 'The Dinner Game', 140, DEFAULT, 'Comedy');</pre> <p>This example inserts some rows into table films from a table tmp_films with the same column layout as films:</p>
 <pre>INSERT INTO films SELECT * FROM tmp_films WHERE date_prod &lt; '2004-05-07';</pre> <p>This example inserts into array columns:</p>
 <pre>-- Create an empty 3x3 gameboard for noughts-and-crosses
INSERT INTO tictactoe (game, board[1:3][1:3])
    VALUES (1, '{{&quot; &quot;,&quot; &quot;,&quot; &quot;},{&quot; &quot;,&quot; &quot;,&quot; &quot;},{&quot; &quot;,&quot; &quot;,&quot; &quot;}}');
-- The subscripts in the above example aren't really needed
INSERT INTO tictactoe (game, board)
    VALUES (2, '{{X,&quot; &quot;,&quot; &quot;},{&quot; &quot;,O,&quot; &quot;},{&quot; &quot;,X,&quot; &quot;}}');</pre> <p>Insert a single row into table distributors, returning the sequence number generated by the DEFAULT clause:</p>
 <pre>INSERT INTO distributors (did, dname) VALUES (DEFAULT, 'XYZ Widgets')
   RETURNING did;</pre> <p>Increment the sales count of the salesperson who manages the account for Acme Corporation, and record the whole updated row along with current time in a log table:</p>
 <pre>WITH upd AS (
  UPDATE employees SET sales_count = sales_count + 1 WHERE id =
    (SELECT sales_person FROM accounts WHERE name = 'Acme Corporation')
    RETURNING *
)
INSERT INTO employees_log SELECT *, current_timestamp FROM upd;</pre> <p>Insert or update new distributors as appropriate. Assumes a unique index has been defined that constrains values appearing in the did column. Note that the special <i>excluded</i> table is used to reference values originally proposed for insertion:</p>
 <pre>INSERT INTO distributors (did, dname)
    VALUES (5, 'Gizmo Transglobal'), (6, 'Associated Computing, Inc')
    ON CONFLICT (did) DO UPDATE SET dname = EXCLUDED.dname;</pre> <p>Insert or update new distributors as above, returning information about any existing values that were updated, together with the new data inserted. Note that the returned values for old_did and old_dname will be NULL for non-conflicting rows:</p>
 <pre>INSERT INTO distributors (did, dname)
    VALUES (5, 'Gizmo Transglobal'), (6, 'Associated Computing, Inc')
    ON CONFLICT (did) DO UPDATE SET dname = EXCLUDED.dname
    RETURNING old.did AS old_did, old.dname AS old_dname,
              new.did AS new_did, new.dname AS new_dname;</pre> <p>Insert a distributor, or do nothing for rows proposed for insertion when an existing, excluded row (a row with a matching constrained column or columns after before row insert triggers fire) exists. Example assumes a unique index has been defined that constrains values appearing in the did column:</p>
 <pre>INSERT INTO distributors (did, dname) VALUES (7, 'Redline GmbH')
    ON CONFLICT (did) DO NOTHING;</pre> <p>Insert or update new distributors as appropriate. Example assumes a unique index has been defined that constrains values appearing in the did column. WHERE clause is used to limit the rows actually updated (any existing row not updated will still be locked, though):</p>
 <pre>-- Don't update existing distributors based in a certain ZIP code
INSERT INTO distributors AS d (did, dname) VALUES (8, 'Anvil Distribution')
    ON CONFLICT (did) DO UPDATE
    SET dname = EXCLUDED.dname || ' (formerly ' || d.dname || ')'
    WHERE d.zipcode &lt;&gt; '21201';
-- Name a constraint directly in the statement (uses associated
-- index to arbitrate taking the DO NOTHING action)
INSERT INTO distributors (did, dname) VALUES (9, 'Antwerp Design')
    ON CONFLICT ON CONSTRAINT distributors_pkey DO NOTHING;</pre> <p>Insert new distributor if possible; otherwise DO NOTHING. Example assumes a unique index has been defined that constrains values appearing in the did column on a subset of rows where the is_active Boolean column evaluates to true:</p>
 <pre>-- This statement could infer a partial unique index on &quot;did&quot;
-- with a predicate of &quot;WHERE is_active&quot;, but it could also
-- just use a regular unique constraint on &quot;did&quot;
INSERT INTO distributors (did, dname) VALUES (10, 'Conrad International')
    ON CONFLICT (did) WHERE is_active DO NOTHING;</pre> <h2>COMPATIBILITY</h2>
<p><b>INSERT</b> conforms to the SQL standard, except that the RETURNING clause is a PostgreSQL extension, as is the ability to use WITH with <b>INSERT</b>, and the ability to specify an alternative action with ON CONFLICT. Also, the case in which a column name list is omitted, but not all the columns are filled from the VALUES clause or <i>query</i>, is disallowed by the standard. If you prefer a more SQL standard conforming statement than ON CONFLICT, see <b>MERGE</b>(7).</p>
<p>The SQL standard specifies that OVERRIDING SYSTEM VALUE can only be specified if an identity column that is generated always exists. PostgreSQL allows the clause in any case and ignores it if it is not applicable.</p>
<p>Possible limitations of the <i>query</i> clause are documented under <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7).</p>
