---
title: "values(7)"
name: "values"
section: "7"
letter: "v"
url: "/docs/linux/man/7-values/"
description: "values – compute a set of rows"
---

<p>VALUES – compute a set of rows</p> <h2>SYNOPSIS</h2>
<pre><code>VALUES ( expression [, ...] ) [, ...]
    [ ORDER BY sort_expression [ ASC | DESC | USING operator ] [, ...] ]
    [ LIMIT { count | ALL } ]
    [ OFFSET start [ ROW | ROWS ] ]
    [ FETCH { FIRST | NEXT } [ count ] { ROW | ROWS } ONLY ]</code></pre><h2>DESCRIPTION</h2>
<p><b>VALUES</b> computes a row value or set of row values specified by value expressions. It is most commonly used to generate a “constant table” within a larger command, but it can be used on its own.</p>
<p>When more than one row is specified, all the rows must have the same number of elements. The data types of the resulting table's columns are determined by combining the explicit or inferred types of the expressions appearing in that column, using the same rules as for UNION (see Section 10.5).</p>
<p>Within larger commands, <b>VALUES</b> is syntactically allowed anywhere that <b>SELECT</b> is. Because it is treated like a <b>SELECT</b> by the grammar, it is possible to use the ORDER BY, LIMIT (or equivalently FETCH FIRST), and OFFSET clauses with a <b>VALUES</b> command.</p> <h2>PARAMETERS</h2>
<p><i>expression</i></p>
<p>A constant or expression to compute and insert at the indicated place in the resulting table (set of rows). In a <b>VALUES</b> list appearing at the top level of an <b>INSERT</b>, an <i>expression</i> can be replaced by DEFAULT to indicate that the destination column's default value should be inserted. DEFAULT cannot be used when <b>VALUES</b> appears in other contexts.</p>
<p><i>sort_expression</i></p>
<p>An expression or integer constant indicating how to sort the result rows. This expression can refer to the columns of the <b>VALUES</b> result as column1, column2, etc. For more details see ORDER BY Clause in the <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) documentation.</p>
<p><i>operator</i></p>
<p>A sorting operator. For details see ORDER BY Clause in the <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) documentation.</p>
<p><i>count</i></p>
<p>The maximum number of rows to return. For details see LIMIT Clause in the <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) documentation.</p>
<p><i>start</i></p>
<p>The number of rows to skip before starting to return rows. For details see LIMIT Clause in the <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7) documentation.</p> <h2>NOTES</h2>
<p><b>VALUES</b> lists with very large numbers of rows should be avoided, as you might encounter out-of-memory failures or poor performance. <b>VALUES</b> appearing within <b>INSERT</b> is a special case (because the desired column types are known from the <b>INSERT</b>'s target table, and need not be inferred by scanning the <b>VALUES</b> list), so it can handle larger lists than are practical in other contexts.</p> <h2>EXAMPLES</h2>
<p>A bare <b>VALUES</b> command:</p>
 <pre>VALUES (1, 'one'), (2, 'two'), (3, 'three');</pre> <p>This will return a table of two columns and three rows. It's effectively equivalent to:</p>
 <pre>SELECT 1 AS column1, 'one' AS column2
UNION ALL
SELECT 2, 'two'
UNION ALL
SELECT 3, 'three';</pre> <p>More usually, <b>VALUES</b> is used within a larger SQL command. The most common use is in <b>INSERT</b>:</p>
 <pre>INSERT INTO films (code, title, did, date_prod, kind)
    VALUES ('T_601', 'Yojimbo', 106, '1961-06-16', 'Drama');</pre> <p>In the context of <b>INSERT</b>, entries of a <b>VALUES</b> list can be DEFAULT to indicate that the column default should be used here instead of specifying a value:</p>
 <pre>INSERT INTO films VALUES
    ('UA502', 'Bananas', 105, DEFAULT, 'Comedy', '82 minutes'),
    ('T_601', 'Yojimbo', 106, DEFAULT, 'Drama', DEFAULT);</pre> <p><b>VALUES</b> can also be used where a sub-<b>SELECT</b> might be written, for example in a FROM clause:</p>
 <pre>SELECT f.*
  FROM films f, (VALUES('MGM', 'Horror'), ('UA', 'Sci-Fi')) AS t (studio, kind)
  WHERE f.studio = t.studio AND f.kind = t.kind;
UPDATE employees SET salary = salary * v.increase
  FROM (VALUES(1, 200000, 1.2), (2, 400000, 1.4)) AS v (depno, target, increase)
  WHERE employees.depno = v.depno AND employees.sales &gt;= v.target;</pre> <p>Note that if <b>VALUES</b> is used in a FROM clause, a table alias is optional. Assigning alias names to the columns of the <b>VALUES</b> list is optional, but is good practice. (The default column names for <b>VALUES</b> are column1, column2, etc. in PostgreSQL, but these names might be different in other database systems.)</p>
<p>When <b>VALUES</b> is used in <b>INSERT</b>, the values are all automatically coerced to the data type of the corresponding destination column. When it's used in other contexts, it might be necessary to specify the correct data type. If the entries are all quoted literal constants, coercing the first is sufficient to determine the assumed type for all:</p>
 <pre>SELECT * FROM machines
WHERE ip_address IN (VALUES('192.168.0.1'::inet), ('192.168.0.10'), ('192.168.1.43'));</pre> 
<p><br/>
<b>Tip</b>
</p><p>For simple IN tests, it's better to rely on the list-of-scalars form of IN than to write a <b>VALUES</b> query as shown above. The list of scalars method requires less writing and is often more efficient.</p>
 <h2>COMPATIBILITY</h2>
<p><b>VALUES</b> conforms to the SQL standard. LIMIT and OFFSET are PostgreSQL extensions; see also under <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-insert/">INSERT</a></b>(7), <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7)</p>
