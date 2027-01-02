---
title: "Rose::DB::Object::QueryBuilder(3)"
name: "rose-db-object-querybuilder"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-querybuilder/"
description: "Rose::DB::Object::QueryBuilder – Build SQL queries on behalf of Rose::DB::Object::Manager."
---

<p>Rose::DB::Object::QueryBuilder – Build SQL queries on behalf of Rose::DB::Object::Manager.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Rose::DB::Object::QueryBuilder qw(build_select);
    # Build simple query
    $sql = build_select
    (
      dbh     =&gt; $dbh,
      select  =&gt; 'COUNT(*)',
      tables  =&gt; [ 'articles' ],
      columns =&gt; { articles =&gt; [ qw(id category type title date) ] },
      query   =&gt;
      [
        category =&gt; [ 'sports', 'science' ],
        type     =&gt; 'news',
        title    =&gt; { like =&gt; [ '%million%', 
                                '%resident%' ] },
      ],
      query_is_sql =&gt; 1);
    $sth = $dbh-&gt;prepare($sql);
    $sth-&gt;execute;
    $count = $sth-&gt;fetchrow_array;
    ...
    # Return query with placeholders, plus bind values
    ($sql, $bind) = build_select
    (
      dbh     =&gt; $dbh,
      tables  =&gt; [ 'articles' ],
      columns =&gt; { articles =&gt; [ qw(id category type title date) ] },
      query   =&gt;
      [
        category =&gt; [ 'sports', 'science' ],
        type     =&gt; 'news',
        title    =&gt; { like =&gt; [ '%million%', 
                                '%resident%' ] },
      ],
      query_is_sql =&gt; 1,
      sort_by      =&gt; 'title DESC, category',
      limit        =&gt; 5);
    $sth = $dbh-&gt;prepare($sql);
    $sth-&gt;execute(@$bind);
    while($row = $sth-&gt;fetchrow_hashref) { ... }
    ...
    # Coerce query values into the right format
    ($sql, $bind) = build_select
    (
      db      =&gt; $db,
      tables  =&gt; [ 'articles' ],
      columns =&gt; { articles =&gt; [ qw(id category type title date) ] },
      classes =&gt; { articles =&gt; 'Article' },
      query   =&gt;
      [
        type     =&gt; 'news',
        date     =&gt; { lt =&gt; 'now' },
        date     =&gt; { gt =&gt; DateTime-&gt;new(...) },
      ],
      sort_by      =&gt; 'title DESC, category',
      limit        =&gt; 5);
    $sth = $dbh-&gt;prepare($sql);
    $sth-&gt;execute(@$bind);</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::QueryBuilder is used to build SQL queries, primarily in service of the Rose::DB::Object::Manager class. It (optionally) exports two functions: <b>build_select()</b> and <b>build_where_clause()</b>.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>build_select PARAMS</b></dt> 
<dd>Returns an SQL &quot;select&quot; query string (in scalar context) or an SQL &quot;select&quot; query string with placeholders and a reference to an array of bind values (in list context) constructed based on PARAMS. Valid PARAMS are described below.</dd>
</dl> <dl> 
<dt><b>clauses CLAUSES</b></dt> 
<dd>A reference to an array of extra SQL clauses to add to the &quot;WHERE&quot; portion of the query string. This is the obligatory &quot;escape hatch&quot; for clauses that are not supported by arguments to the query parameter.</dd> 
<dt><b>columns HASHREF</b></dt> 
<dd>A reference to a hash keyed by table name, each of which points to a reference to an array of the names of the columns in that table. Example:  <pre>    $sql = build_select(columns =&gt; 
                        {
                          table1 =&gt; [ 'col1', 'col2', ... ],
                          table2 =&gt; [ 'col1', 'col2', ... ],
                          ...
                        });
    </pre> <p>This argument is required.</p> </dd> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object. This argument is required if query_is_sql is false or omitted.</dd> 
<dt><b>dbh DBH</b></dt> 
<dd>A DBI database handle already connected to the correct database. If this argument is omitted, an attempt will be made to extract a database handle from the db argument. If this fails, or if there is no db argument, a fatal error will occur.</dd> 
<dt><b>group_by CLAUSE</b></dt> 
<dd>A fully formed SQL &quot;GROUP BY ...&quot; clause, sans the words &quot;GROUP BY&quot;, or a reference to an array of strings to be joined with a comma and appended to the &quot;GROUP BY&quot; clause.</dd> 
<dt><b>limit NUMBER</b></dt> 
<dd>A number to use in the &quot;LIMIT ...&quot; clause.</dd> 
<dt><b>logic LOGIC</b></dt> 
<dd>A string indicating the logic that will be used to join the statements in the WHERE clause. Valid values for LOGIC are &quot;AND&quot; and &quot;OR&quot;. If omitted, it defaults to &quot;AND&quot;.</dd> 
<dt><b>pretty BOOL</b></dt> 
<dd>If true, the SQL returned will have slightly nicer formatting.</dd> 
<dt><b>query PARAMS</b></dt> 
<dd>The query parameters, passed as a reference to an array of name/value pairs, scalar references, or array references. PARAMS may include an arbitrary list of selection parameters used to modify the &quot;WHERE&quot; clause of the SQL select statement. Any query parameter that is not in one of the forms described below will cause a fatal error. <p>Valid selection parameters are described below, along with the SQL clause they add to the select statement.</p> <p>Simple equality:</p>  <pre>    'NAME'  =&gt; &quot;foo&quot;        # COLUMN = 'foo'
    '!NAME' =&gt; &quot;foo&quot;        # NOT(COLUMN = 'foo')
    'NAME'  =&gt; [ &quot;a&quot;, &quot;b&quot; ] # COLUMN IN ('a', 'b')
    '!NAME' =&gt; [ &quot;a&quot;, &quot;b&quot; ] # COLUMN NOT(IN ('a', 'b'))
    </pre> <p>Is/is not null:</p>  <pre>    'NAME'  =&gt; undef            # COLUMN IS NULL
    '!NAME' =&gt; undef            # COLUMN IS NOT NULL
    'NAME'  =&gt; { eq =&gt; undef }  # COLUMN IS NULL
    'NAME'  =&gt; { ne =&gt; undef }  # COLUMN IS NOT NULL
    </pre> <p>Comparisons:</p>  <pre>    NAME =&gt; { OP =&gt; &quot;foo&quot; } # COLUMN OP 'foo'
    # (COLUMN OP 'foo' OR COLUMN OP 'goo')
    NAME =&gt; { OP =&gt; [ &quot;foo&quot;, &quot;goo&quot; ] }
    </pre> <p>&quot;OP&quot; can be any of the following:</p>  <pre>    OP                  SQL operator
    -------------       ------------
    similar             SIMILAR TO
    match               ~
    imatch              ~*
    regex, regexp       REGEXP
    like                LIKE
    ilike               ILIKE
    rlike               RLIKE
    is                  IS
    is_not              IS NOT
    ne                  &lt;&gt;
    eq                  =
    lt                  &lt;
    gt                  &gt;
    le                  &lt;=
    ge                  &gt;=
    </pre> <p>Ranges:</p>  <pre>    NAME =&gt; { between =&gt; [ 1, 99 ] } # COLUMN BETWEEN 1 AND 99
    NAME =&gt; { gt_lt =&gt; [ 1, 99 ] } # (COLUMN &gt; 1 AND &lt; 99)
    NAME =&gt; { gt_le =&gt; [ 1, 99 ] } # (COLUMN &gt; 1 AND &lt;= 99)
    NAME =&gt; { ge_lt =&gt; [ 1, 99 ] } # (COLUMN &gt;= 1 AND &lt; 99)
    NAME =&gt; { ge_le =&gt; [ 1, 99 ] } # (COLUMN &gt;= 1 AND &lt;= 99)
    </pre> <p>If a value is a reference to a scalar, that scalar is &quot;inlined&quot; without any quoting.</p>  <pre>    'NAME' =&gt; \&quot;foo&quot;        # COLUMN = foo
    'NAME' =&gt; [ &quot;a&quot;, \&quot;b&quot; ] # COLUMN IN ('a', b)
    </pre> <p>Undefined values are translated to the keyword NULL when included in a multi-value comparison.</p>  <pre>    'NAME' =&gt; [ &quot;a&quot;, undef ] # COLUMN IN ('a', NULL)
    </pre> <p>Set operations:</p>  <pre>    ### Informix (default) ###
    # A IN COLUMN
    'NAME' =&gt; { in_set =&gt; 'A' } 
    # NOT(A IN COLUMN)
    '!NAME' =&gt; { in_set =&gt; 'A' } 
    # (A IN COLUMN OR B IN COLUMN)
    'NAME' =&gt; { in_set =&gt; [ 'A', 'B'] } 
    'NAME' =&gt; { any_in_set =&gt; [ 'A', 'B'] } 
    # NOT(A IN COLUMN) AND NOT(B IN COLUMN)
    '!NAME' =&gt; { in_set =&gt; [ 'A', 'B'] } 
    '!NAME' =&gt; { any_in_set =&gt; [ 'A', 'B'] } 
    # (A IN COLUMN AND B IN COLUMN)
    'NAME' =&gt; { all_in_set =&gt; [ 'A', 'B'] } 
    # NOT(A IN COLUMN AND B IN COLUMN)
    '!NAME' =&gt; { all_in_set =&gt; [ 'A', 'B'] } 
    ### MySQL (requires db parameter)  ###
    # FIND_IN_SET(A, COLUMN) &gt; 0
    'NAME' =&gt; { in_set =&gt; 'A' } 
    # NOT(FIND_IN_SET(A, COLUMN) &gt; 0)
    '!NAME' =&gt; { in_set =&gt; 'A' } 
    # (FIND_IN_SET(A, COLUMN) &gt; 0 OR FIND_IN_SET(B, COLUMN) &gt; 0)
    'NAME' =&gt; { in_set =&gt; [ 'A', 'B'] } 
    'NAME' =&gt; { any_in_set =&gt; [ 'A', 'B'] } 
    # NOT(FIND_IN_SET(A, COLUMN) &gt; 0) AND NOT(FIND_IN_SET(B, COLUMN) &gt; 0)
    '!NAME' =&gt; { in_set =&gt; [ 'A', 'B'] } 
    '!NAME' =&gt; { any_in_set =&gt; [ 'A', 'B'] } 
    # (FIND_IN_SET(A, COLUMN) &gt; 0 AND FIND_IN_SET(B, COLUMN) &gt; 0)
    'NAME' =&gt; { all_in_set =&gt; [ 'A', 'B'] } 
    # NOT(FIND_IN_SET(A, COLUMN) &gt; 0 AND FIND_IN_SET(B, COLUMN) &gt; 0)
    '!NAME' =&gt; { all_in_set =&gt; [ 'A', 'B'] }
    </pre> <p>Array operations:</p>  <pre>    # A = ANY(COLUMN)
    'NAME' =&gt; { in_array =&gt; 'A' } 
    # NOT(A = ANY(COLUMN))
    '!NAME' =&gt; { in_array =&gt; 'A' } 
    # (A = ANY(COLUMN) OR B = ANY(COLUMN))
    'NAME' =&gt; { in_array =&gt; [ 'A', 'B'] } 
    'NAME' =&gt; { any_in_array =&gt; [ 'A', 'B'] } 
    # NOT(A = ANY(COLUMN) OR B = ANY(COLUMN))
    '!NAME' =&gt; { in_array =&gt; [ 'A', 'B'] } 
    '!NAME' =&gt; { any_in_array =&gt; [ 'A', 'B'] } 
    # (A = ANY(COLUMN) AND B = ANY(COLUMN))
    'NAME' =&gt; { all_in_array =&gt; [ 'A', 'B'] } 
    # NOT(A = ANY(COLUMN) AND B = ANY(COLUMN))
    '!NAME' =&gt; { all_in_array =&gt; [ 'A', 'B'] }
    </pre> <p>PostgreSQL ltree operations:</p>  <pre>    OP                  SQL operator
    -------------       ------------
    ltree_ancestor      @&gt;
    ltree_descendant    &lt;@
    ltree_query         ~
    ltree_ltxtquery     @
    ltree_concat        ||
    </pre> <p>Any of the operations described above can have &quot;_sql&quot; appended to indicate that the corresponding values are to be &quot;inlined&quot; (i.e., included in the SQL query as-is, with no quoting of any kind). This is useful for comparing two columns. For example, this query:</p>  <pre>    query =&gt; [ legs =&gt; { gt_sql =&gt; 'eyes' } ]
    </pre> <p>would produce this SQL:</p>  <pre>    SELECT ... FROM animals WHERE legs &gt; eyes
    </pre> <p>where &quot;legs&quot; and &quot;eyes&quot; are both left unquoted.</p> <p>The same NAME string may be repeated multiple times. (This is the primary reason that the query is a reference to an <i>array</i> of name/value pairs, rather than a reference to a hash, which would only allow each NAME once.) Example:</p>  <pre>    query =&gt;
    [
      age =&gt; { gt =&gt; 10 },
      age =&gt; { lt =&gt; 20 },
    ]
    </pre> <p>The string &quot;NAME&quot; can take many forms, each of which eventually resolves to a database column (COLUMN in the examples above).</p> <p>Literal SQL can be included by providing a reference to a scalar:</p>  <pre>    \'mycol &gt; 123'
    </pre> <p>To use placeholders and bind values, pass a reference to an array containing a scalar reference to the literal SQL with placeholders as the first item, followed by a list of values to bind:</p>  <pre>    [ \'mycol &gt; ?' =&gt; 123 ]
    </pre> </dd>
</dl> <dl> 
<dt>&quot;column&quot;</dt> 
<dd>A bare column name. If the query includes more than one table, the column name may be ambiguous if it appears in two or more tables. In that case, a fatal error will occur. To solve this, use one of the less ambiguous forms below.</dd> 
<dt>&quot;table.column&quot;</dt> 
<dd>A column name and a table name joined by a dot. This is the &quot;fully qualified&quot; column name.</dd> 
<dt>&quot;tN.column&quot;</dt> 
<dd>A column name and a table alias joined by a dot. The table alias is in the form &quot;tN&quot;, where &quot;N&quot; is a number starting from 1. See the documentation for tables parameter below to learn how table aliases are assigned to tables.</dd> 
<dt>Any of the above prefixed with &quot;!&quot;</dt> 
<dd>This indicates the negation of the specified condition.</dd>
</dl> <p>If query_is_sql is false or omitted, then NAME can also take on these additional forms:</p>
<dl> 
<dt>&quot;method&quot;</dt> 
<dd>A get_set column method name from a Rose::DB::Object-derived class fronting one of the tables being queried. There may be ambiguity here if the same method name is defined on more than one of the classes involved in the query. In such a case, the method will be mapped to the first Rose::DB::Object-derived class that contains a method by that name, considered in the order that the tables are provided in the tables parameter.</dd> 
<dt>&quot;!method&quot;</dt> 
<dd>This indicates the negation of the specified condition.</dd>
</dl> <p>Un-prefixed column or method names that are ambiguous (i.e., exist in more than one of the tables being queried) are considered to be part of the primary table (&quot;t1&quot;).</p>
<p>Finally, in the case of apparently intractable ambiguity, like when a table name is the same as another table's alias, remember that you can always use the &quot;tn_&quot;-prefixed column name aliases, which are unique within a given query.</p>
<p>All of these clauses are joined by logic (default: &quot;AND&quot;) in the final query. Example:</p>

<pre>    $sql = build_select
    (
      dbh     =&gt; $dbh,
      select  =&gt; 'id, title',
      tables  =&gt; [ 'articles' ],
      columns =&gt; { articles =&gt; [ qw(id category type title) ] },
      query   =&gt;
      [
        category =&gt; [ 'sports', 'science' ],
        type     =&gt; 'news',
        title    =&gt; { like =&gt; [ '%million%', 
                                '%resident%' ] },
      ],
      query_is_sql =&gt; 1);
</pre>
<p>The above returns an SQL statement something like this:</p>

<pre>    SELECT id, title FROM articles WHERE
      category IN ('sports', 'science')
      AND
      type = 'news'
      AND
      (title LIKE '%million%' OR title LIKE '%resident%')
    LIMIT 5
</pre>
<p>Nested boolean logic is possible using the special keywords &quot;and&quot; and &quot;or&quot; (case insensitive). Example:</p>

<pre>    $sql = build_select
    (
      dbh     =&gt; $dbh,
      select  =&gt; 'id, title',
      tables  =&gt; [ 'articles' ],
      columns =&gt; { articles =&gt; [ qw(id category type title) ] },
      query   =&gt;
      [
        or =&gt;
        [
          and =&gt; [ category =&gt; undef, type =&gt; 'aux' ],
          category =&gt; [ 'sports', 'science' ],
        ],
        type     =&gt; 'news',
        title    =&gt; { like =&gt; [ '%million%', 
                                '%resident%' ] },
      ],
      query_is_sql =&gt; 1);
</pre>
<p>which returns an SQL statement something like this:</p>

<pre>    SELECT id, title FROM articles WHERE
      (
        (
          category IS NULL AND
          type = 'aux'
        ) 
        OR category IN ('sports', 'science')
      )
      AND
      type = 'news'
      AND
      (title LIKE '%million%' OR title LIKE '%resident%')
</pre>
<p>The &quot;and&quot; and &quot;or&quot; keywords can be used multiple times within a query (just like all other NAME specifiers described earlier) and can be arbitrarily nested.</p>
<p>If you have a column named &quot;and&quot; or &quot;or&quot;, you'll have to use the fully-qualified (table.column) or alias-qualified (tN.column) forms in order to address that column.</p>
<p>If query_is_sql is false or omitted, all of the parameter values are passed through the parse_value() and format_value() methods of their corresponding Rose::DB::Object::Metadata::Column-derived column objects.</p>
<p>If a column object returns true from its <b>manager_uses_method()</b> method, then its parameter value is passed through the corresponding Rose::DB::Object-derived object method instead.</p>
<p>Example:</p>

<pre>    $dt = DateTime-&gt;new(year =&gt; 2001, month =&gt; 1, day =&gt; 31);
    $sql = build_select
    (
      db      =&gt; $db,
      select  =&gt; 'id, category',
      tables  =&gt; [ 'articles' ],
      columns =&gt; { articles =&gt; [ qw(id category type date) ] },
      classes =&gt; { articles =&gt; 'Article' },
      query   =&gt;
      [
        type  =&gt; 'news',
        date  =&gt; { lt =&gt; '12/25/2003 8pm' },
        date  =&gt; { gt =&gt; $dt },
      ],
      sort_by =&gt; 'id DESC, category',
      limit   =&gt; 5);
</pre>
<p>The above returns an SQL statement something like this:</p>

<pre>    SELECT id, category FROM articles WHERE
      type = 'news'
      AND
      date &lt; '2003-12-25 20:00:00'
      AND
      date &gt; '2001-01-31 00:00:00'
    ORDER BY id DESC, category
    LIMIT 5
</pre>
<p>Finally, here's an example using more than one table:</p>

<pre>    $dt = DateTime-&gt;new(year =&gt; 2001, month =&gt; 1, day =&gt; 31);
    $sql = build_select
    (
      db      =&gt; $db,
      tables  =&gt; [ 'articles', 'categories' ],
      columns =&gt;
      {
        articles   =&gt; [ qw(id name category_id date) ],
        categories =&gt; [ qw(id name description) ],
      },
      classes =&gt;
      {
        articles   =&gt; 'Article',
        categories =&gt; 'Category',
      },
      query   =&gt;
      [
        '!t1.name' =&gt; { like =&gt; '%foo%' },
        t2.name    =&gt; 'news',
        date       =&gt; { lt =&gt; '12/25/2003 8pm' },
        date       =&gt; { gt =&gt; $dt },
      ],
      clauses =&gt;
      [
        't1.category_id = t2.id',
      ],
      sort_by      =&gt; 'articles.name DESC, t2.name',
      limit        =&gt; 5);
</pre>
<p>The above returns an SQL statement something like this:</p>

<pre>    SELECT
      t1.id,
      t1.name,
      t1.category_id,
      t1.date,
      t2.id,
      t2.name,
      t2.description
    FROM
      articles   t1,
      categories t2
    WHERE
      t1.category_id = t2.id
      AND
      NOT(t1.name LIKE '%foo%')
      AND
      t2.name = 'news'
      AND
      t1.date &lt; '2003-12-25 20:00:00'
      AND
      t1.date &gt; '2001-01-31 00:00:00'
    ORDER BY articles.name DESC, t2.name
    LIMIT 5
</pre> <dl> 
<dt><b>query_is_sql BOOL</b></dt> 
<dd>If omitted, this boolean flag is false. If true, then the values of the query parameters are taken as literal strings that are suitable for direct use in SQL queries. Example:  <pre>    $sql = build_select
    (
      query_is_sql =&gt; 1,
      query =&gt;
      [
        date =&gt; { lt =&gt; '2003-12-25 20:00:00' },
      ],
      ...
    );
    </pre> <p>Here the date value &quot;2003-12-25 20:00:00&quot; must be in the format that the current database expects for columns of that data type.</p> <p>But if query_is_sql is false or omitted, then any query value that can be handled by the Rose::DB::Object-derived object method that services the corresponding database column is valid. (Note that this is only possible when this method is called from one of the built-in Rose::DB::Object::Manager methods, e.g., <b>get_objects()</b>.)</p> <p>Example:</p>  <pre>    $dt = DateTime-&gt;new(year =&gt; 2001, month =&gt; 1, day =&gt; 31);
    $sql = build_select
    (
      query =&gt;
      [
        date =&gt; { gt =&gt; $dt },
        date =&gt; { lt =&gt; '12/25/2003 8pm' },
      ],
      ...
    );
    </pre> <p>Here a DateTime object and a loosely formatted date are passed as values. Provided the Rose::DB::Object-derived object method that services the &quot;date&quot; column can handle such values, they will be parsed and formatted as appropriate for the current database.</p> <p>The advantage of this approach is that the query values do not have to be so rigorously specified, nor do they have to be in a database-specific format.</p> <p>The disadvantage is that all of this parsing and formatting is done for every query value, and that adds additional overhead to each call.</p> <p>Usually, this overhead is dwarfed by the time required for the database to service the query, and, perhaps more importantly, the reduced maintenance headache and busywork required to properly format all query values.</p> </dd> 
<dt><b>select COLUMNS</b></dt> 
<dd>The names of the columns to select from the table. COLUMNS may be a string of comma-separated column names, or a reference to an array of column names. If this parameter is omitted, it defaults to all of the columns in all of the tables participating in the query (according to the value of the columns argument).</dd> 
<dt><b>sort_by [ CLAUSE | ARRAYREF ]</b></dt> 
<dd>A fully formed SQL &quot;ORDER BY ...&quot; clause, sans the words &quot;ORDER BY&quot;, or a reference to an array of strings to be joined with a comma and appended to the &quot;ORDER BY&quot; clause. <p>If an item in the referenced array is itself a reference to a scalar, then that item will be dereferenced and passed through unmodified.</p> </dd> 
<dt><b>tables TABLES</b></dt> 
<dd>A reference to an array of table names. This argument is required. A fatal error will occur if it is omitted. <p>If more than one table is in the list, then each table is aliased to &quot;tN&quot;, where N is an ascending number starting with 1. The tables are numbered according to their order in TABLES. Example:</p>  <pre>    $sql = build_select(tables =&gt; [ 'foo', 'bar', 'baz' ], ...);
    print $sql;
    # SELECT ... FROM
    #   foo AS t1,
    #   bar AS t2,
    #   baz AS t3
    # ...
    </pre> <p>Furthermore, if there is no explicit value for the select parameter and if the unique_aliases parameter is set to true, then each selected column is aliased with a &quot;tN_&quot; prefix in a multi-table query. Example:</p>  <pre>    SELECT
      t1.id    AS t1_id,
      t1.name  AS t1_name,
      t2.id    AS t2_id,
      t2.name  AS t2_name
    FROM
      foo AS t1,
      bar AS t2
    WHERE
      ...
    </pre> <p>These unique aliases provide a technique of last resort for unambiguously addressing a column in a query clause.</p> </dd> 
<dt><b>unique_aliases BOOL</b></dt> 
<dd>If true, then each selected column will be given a unique alias by prefixing it with its table alias and an underscore. The default value is false. See the documentation for the tables parameter above for an example.</dd>
</dl> 
<dl> 
<dt><b>build_where_clause PARAMS</b></dt> 
<dd>This works the same as the <b>build_select()</b> function, except that it only returns the &quot;WHERE&quot; clause of the SQL query, sans the word &quot;WHERE&quot; and prefixed with a single space.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
