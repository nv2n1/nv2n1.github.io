---
title: "SQL::Statement::Syntax(3)"
name: "sql-statement-syntax"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-syntax/"
description: "SQL::Statement::Syntax – documentation of SQL::Statement's SQL Syntax"
---

<p>SQL::Statement::Syntax – documentation of SQL::Statement's SQL Syntax</p> <h2>SYNOPSIS</h2>
<pre><code>See SQL::Statement for usage.</code></pre><h2>DESCRIPTION</h2>
<p>The SQL::Statement module can be used either from a DBI driver like DBD::CSV or directly. The syntax below applies to both situations. In the case of DBDs, each DBD can implement its own sub-dialect so be sure to check the DBD documentation also.</p>
<p>SQL::Statement is meant primarily as a base class for DBD drivers and as such concentrates on a small but useful subset of SQL. It does *not* in any way pretend to be a complete SQL parser for all dialects of SQL. The module will continue to add new supported syntax, and users may also extend the syntax (see &quot;#Extending the SQL syntax&quot;).</p> <h2>USAGE</h2> <h3>Default Supported SQL syntax - Summary</h3>
<p><b>SQL Statements</b></p>

<pre>   CALL &lt;function&gt;
   CREATE [TEMP] TABLE &lt;table&gt; &lt;column_def_clause&gt;
   CREATE [TEMP] TABLE &lt;table&gt; AS &lt;select statement&gt;
   CREATE [TEMP] TABLE &lt;table&gt; AS IMPORT()
   CREATE FUNCTION &lt;user_defined_function&gt; [ NAME &lt;perl_subroutine&gt; ]
   CREATE KEYWORD  &lt;user_defined_keyword&gt;  [ NAME &lt;perl_subroutine&gt; ]
   CREATE OPERATOR &lt;user_defined_operator&gt; [ NAME &lt;perl_subroutine&gt; ]
   CREATE TYPE     &lt;user_defined_type&gt;     [ NAME &lt;perl_subroutine&gt; ]
   DELETE FROM &lt;table&gt; [&lt;where_clause&gt;]
   DROP TABLE [IF EXISTS] &lt;table&gt;
   DROP FUNCTION &lt;function&gt;
   DROP KEYWORD  &lt;keyword&gt;
   DROP OPERATOR &lt;operator&gt;
   DROP TYPE     &lt;type&gt;
   INSERT [INTO] &lt;table&gt; [&lt;column_list&gt;] VALUES &lt;value_list&gt;
   LOAD &lt;user_defined_functions_module&gt;
   SELECT &lt;function&gt;
   SELECT &lt;select_clause&gt;
          &lt;from_clause&gt;
          [&lt;where_clause&gt;]
          [ ORDER BY ocol1 [ASC|DESC], ... ocolN [ASC|DESC]] ]
          [ GROUP BY gcol1 [, ... gcolN] ]
          [ LIMIT [start,] length ]
   UPDATE &lt;table&gt; SET &lt;set_clause&gt; [&lt;where_clause&gt;]
</pre>
<p><b>Explicit Join Qualifiers</b></p>

<pre>   NATURAL, INNER, OUTER, LEFT, RIGHT, FULL
</pre>
<p><b>Built-in Functions</b></p>

<pre>   * Aggregate : MIN, MAX, AVG, SUM, COUNT
   * Date/Time : CURRENT_DATE, CURDATE, CURRENT_TIME, CURTIME, CURRENT_TIMESTAMP, NOW,
                 UNIX_TIMESTAMP
   * String    : ASCII, CHAR, BIT_LENGTH, CHARACTER_LENGTH, CHAR_LENGTH, COALESCE,
                 NVL, IFNULL, CONV, CONCAT, DECODE, HEX, OCT, BIN, INSERT, LEFT, RIGHT,
                 LOCATE, POSITION, LOWER, UPPER, LCASE, UCASE, LTRIM, RTRIM, OCTET_LENGTH,
                 REGEX, REPEAT, REPLACE, SOUNDEX, SPACE, SUBSTITUTE, SUBSTRING, SUBSTR,
                 TRANSLATE, TRIM, UNHEX
   * Numeric   : ABS, CEILING, CEIL, FLOOR, ROUND, EXP, LOG, LN, LOG10, MOD, POWER,
                 RAND, SIGN, SQRT, TRUNCATE, TRUNC
   * Trig      : ACOS, ACOSEC, ACOSECH, ACOSH, ACOT, ACOTAN, ACOTANH, ACOTH, ACSC,
                 ACSCH, ASEC, ASECH, ASIN, ASINH, ATAN, ATAN2, ATANH, COS, COSEC,
                 COSECH, COSH, COT, COTAN, COTANH, COTH, CSC, CSCH, DEG2DEG, DEG2GRAD,
                 DEG2RAD, DEGREES, GRAD2DEG, GRAD2GRAD, GRAD2RAD, PI, RAD2DEG, RAD2GRAD,
                 RAD2RAD, RADIANS, SEC, SECH, SIN, SINH, TAN, TANH
   * System    : DBNAME, USERNAME, USER
</pre>
<p><b>Special Utility Functions</b></p>

<pre>  * IMPORT  - imports a table from an external RDBMS or perl structure
  * RUN     - prepares and executes statements in a file of SQL statements
</pre>
<p><b>Operators and Predicates</b></p>

<pre>   = , &lt;&gt; , &lt; , &gt; , &lt;= , &gt;= , IS [NOT] (NULL|TRUE|FALSE) , LIKE , CLIKE , IN , BETWEEN
</pre>
<p><b>Identifiers</b> and <b>Aliases</b></p>

<pre>   * regular identifiers are case insensitive (though see note on table names)
   * delimited identifiers (inside double quotes) are case sensitive
   * column and table aliases are supported
</pre>
<p><b>Concatenation</b></p>

<pre>   * use either ANSI SQL || or the CONCAT() function
   * e.g. these are the same:  {foo || bar} {CONCAT(foo,bar)}
</pre>
<p><b>Comments</b></p>

<pre>   * comments must occur before or after statements, cannot be embedded
   * SQL-style single line -- and C-style multi-line /* */ comments are supported
</pre>
<p><b>NULLs</b></p>

<pre>   * currently NULLs and empty strings are identical in non-ANSI dialect.
   * use {col IS NULL} to find NULLs, not {col=''} (though both may work depending on dialect)
</pre>
<p>See below for further details.</p> <h3>Syntax - Details</h3>
<p><i>CREATE TABLE</i></p>
<p>Creates permanent and in-memory tables.</p>

<pre> CREATE [TEMP] TABLE &lt;table_name&gt; ( &lt;column_definitions&gt; )
 CREATE [TEMP] TABLE &lt;table_name&gt; AS &lt;select statement&gt;
 CREATE [TEMP] TABLE &lt;table_name&gt; AS IMPORT()
</pre>
<p>Column definitions are standard SQL column names, types, and constraints, see &quot;Column Definitions&quot;.</p>

<pre>  # create a permanent table
  #
  $dbh-&gt;do(&quot;CREATE TABLE qux (id INT PRIMARY KEY,word VARCHAR(30))&quot;);
</pre>
<p>The &quot;AS SELECT&quot; clause creates and populates the new table using the data and column structure specified in the select statement.</p>

<pre>  # create and populate a table from a query to two other tables
  #
  $dbh-&gt;do(&quot;CREATE TABLE qux AS SELECT id,word FROM foo NATURAL JOIN bar&quot;);
</pre>
<p>If the optional keyword TEMP (or its synonym TEMPORARY) is used, the table will be an in-memory table, available for the life of the current database handle or until a DROP TABLE command is issued.</p>

<pre>  # create a temporary table
  #
  $dbh-&gt;do(&quot;CREATE TEMP TABLE qux (id INT PRIMARY KEY,word VARCHAR(30))&quot;);
</pre>
<p>TEMP tables can be modified with SQL commands but the updates are not automatically reflected back to any permanent tables they may be associated with. To save a TEMP table - just use an AS SELECT clause:</p>

<pre> $dbh = DBI-&gt;connect( 'dbi:CSV:' );
 $dbh-&gt;do(&quot;CREATE TEMP TABLE qux_temp AS (id INT, word VARCHAR(30))&quot;);
 #
 # ... modify qux_temp with INSERT, UPDATE, DELETE statements, then save it
 #
 $dbh-&gt;do(&quot;CREATE TABLE qux_permanent AS SELECT * FROM qux_temp&quot;);
</pre>
<p>Tables, both temporary and permanent may also be created directly from perl arrayrefs and from heterogeneous queries to any DBI accessible data source, see the <b>IMPORT()</b> function.</p>

<pre> CREATE [ {LOCAL|GLOBAL} TEMPORARY ] TABLE $table
        (
           $col_1 $col_type1 $col_constraints1,
           ...,
           $col_N $col_typeN $col_constraintsN,
        )
        [ ON COMMIT {DELETE|PRESERVE} ROWS ]
     * col_type must be a valid data type as defined in the
       &quot;valid_data_types&quot; section of the dialect file for the
       current dialect
     * col_constraints may be &quot;PRIMARY KEY&quot; or one or both of
       &quot;UNIQUE&quot; and/or &quot;NOT NULL&quot;
     * IMPORTANT NOTE: temporary tables, data types and column
       constraints are checked for syntax violations but are
       currently otherwise *IGNORED* -- they are recognized by
       the parser, but not by the execution engine
     * The following valid ANSI SQL92 options are not currently
       supported: table constraints, named constraints, check
       constraints, reference constraints, constraint
       attributes, collations, default clauses, domain names as
       data types
</pre>
<p><i>DROP TABLE</i></p>

<pre> DROP TABLE $table [ RESTRICT | CASCADE ]
     * IMPORTANT NOTE: drop behavior (cascade or restrict) is
       checked for valid syntax but is otherwise *IGNORED* -- it
       is recognized by the parser, but not by the execution
       engine
</pre>
<p><i>INSERT INTO</i></p>

<pre> INSERT INTO $table [ ( $col1, ..., $colN ) ] VALUES ( $val1, ... $valN )
     * default values are not currently supported
     * inserting from a subquery is not currently supported
</pre>
<p><i>DELETE FROM</i></p>

<pre> DELETE FROM $table [ WHERE search_condition ]
     * see &quot;search_condition&quot; below
</pre>
<p><i>UPDATE</i></p>

<pre> UPDATE $table SET $col1 = $val1, ... $colN = $valN [ WHERE search_condition ]
     * default values are not currently supported
     * see &quot;search_condition&quot; below
</pre>
<p><i>SELECT</i></p>

<pre>      SELECT select_clause
        FROM from_clause
     [ WHERE search_condition ]
  [ ORDER BY $ocol1 [ASC|DESC], ... $ocolN [ASC|DESC] ]
     [ LIMIT [start,] length ]
      * select clause ::=
             [DISTINCT|ALL] *
           | [DISTINCT|ALL] col1 [,col2, ... colN]
           | set_function1 [,set_function2, ... set_functionN]
      * set function ::=
             COUNT ( [ALL] * )
           | COUNT | MIN | MAX | AVG | SUM ( [DISTINCT|ALL] col_name )
      * from clause ::=
             table1 [, table2, ... tableN]
           | table1 NATURAL [join_type] JOIN table2
           | table1 [join_type] table2 USING (col1,col2, ... colN)
           | table1 [join_type] JOIN table2 ON table1.colA = table2.colB
      * join type ::=
             INNER
           | [OUTER] LEFT | RIGHT | FULL
      * if join_type is not specified, INNER is the default
      * if DISTINCT or ALL is not specified, ALL is the default
      * if start position is omitted from LIMIT clause, position 0 is
        the default
      * ON clauses may only contain equal comparisons and AND combiners
      * self-joins are not currently supported
      * if implicit joins are used, the WHERE clause must contain
        an equijoin condition for each table
      * multiple ANSI joins are not supported; use implicit joins for these
      * this also means that combinations of INNER and non-INNER joins are
        not supported
</pre>
<p><i>SEARCH CONDITION</i></p>

<pre>       [NOT] $val1 $op1 $val1 [ ... AND|OR $valN $opN $valN ]
</pre>
<p><i>OPERATORS</i></p>

<pre>       $op  = |  &lt;&gt; |  &lt; | &gt; | &lt;= | &gt;=
              | IS [NOT] NULL | IS [NOT] TRUE | IS [NOT] FALSE
              | LIKE | CLIKE | BETWEEN | IN
  The &quot;CLIKE&quot; operator works exactly the same as the &quot;LIKE&quot;
  operator, but is case insensitive.  For example:
      WHERE foo LIKE 'bar%'   # succeeds if foo is &quot;barbaz&quot;
                              # fails if foo is &quot;BARBAZ&quot; or &quot;Barbaz&quot;
      WHERE foo CLIKE 'bar%'  # succeeds for &quot;barbaz&quot;, &quot;Barbaz&quot;, and &quot;BARBAZ&quot;
</pre>
<p><i>BUILT-IN AND USER-DEFINED FUNCTIONS</i></p>
<p>There are many built-in functions and you can also create your own new functions from perl subroutines. See SQL::Statement::Functions for documentation of functions.</p>
<p><i>Identifiers (table &amp; column names)</i></p>
<p>Regular identifiers (table and column names *without* quotes around them) are case INSENSITIVE so column foo, fOo, FOO all refer to the same column. Internally they are used in their lower case representation, so do not rely on SQL::Statement retaining your case.</p>
<p>Delimited identifiers (table and column names *with* quotes around them) are case SENSITIVE so column &quot;foo&quot;, &quot;fOo&quot;, &quot;FOO&quot; each refer to different columns.</p>
<p>A delimited identifier is *never* equal to a regular identifier (so &quot;foo&quot; and foo are two different columns). But do not do that :-).</p>
<p>Remember thought that, in DBD::CSV if table names are used directly as file names, the case sensitivity depends on the OS e.g. on Windows files named foo, FOO, and fOo are the same as each other while on Unix they are different.</p>
<p><i>Special Utility SQL Functions</i></p>
<p><b>IMPORT()</b></p>
<p>Imports the data and structure of a table from an external data source into a permanent or temporary table.</p>

<pre> $dbh-&gt;do(&quot;CREATE TABLE qux AS IMPORT(?)&quot;,{},$oracle_sth);
 $dbh-&gt;do(&quot;CREATE TABLE qux AS IMPORT(?)&quot;,{},$AoA);
 $dbh-&gt;do(&quot;CREATE TABLE qux AS IMPORT(?)&quot;,{},$AoH);
</pre>
<p><b>IMPORT()</b> can also be used anywhere that table_names can:</p>

<pre> $sth=$dbh-&gt;prepare(&quot;
    SELECT * FROM IMPORT(?) AS T1 NATURAL JOIN IMPORT(?) AS T2 WHERE T1.id ...
 &quot;);
 $sth-&gt;execute( $pg_sth, $mysql_sth );
</pre>
<p>The <b>IMPORT()</b> function imports the data and structure of a table from an external data source. The <b>IMPORT()</b> function is always used with a placeholder parameter which may be 1) a prepared and executed statement handle for any DBI accessible data source; or 2) an AoA whose first row is column names and whose succeeding rows are data 3) an AoH.</p>
<p>The <b>IMPORT()</b> function may be used in the AS clause of a CREATE statement, and in the FROM clause of any statement. When used in a FROM clause, it should be used with a column alias e.g. SELECT * FROM IMPORT(?) AS TableA WHERE ...</p>
<p>You can also write your own <b>IMPORT()</b> functions to treat anything as a data source. See User-Defined Function in SQL::Statement::Functions.</p>
<p>Examples:</p>

<pre> # create a CSV file from an Oracle query
 #
 $dbh = DBI-&gt;connect('dbi:CSV:');
 $oracle_sth = $oracle_dbh-&gt;prepare($any_oracle_query);
 $oracle_sth-&gt;execute(@params);
 $dbh-&gt;do(&quot;CREATE TABLE qux AS IMPORT(?)&quot;,{},$oracle_sth);
 # create an in-memory table from an AoA
 #
 $dbh      = DBI-&gt;connect( 'dbi:File:' );
 $arrayref = [['id','word'],[1,'foo'],[2,'bar'],];
 $dbh-&gt;do(&quot;CREATE TEMP TABLE qux AS IMPORT(?)&quot;,{},$arrayref);
 # query a join of a PostgreSQL table and a MySQL table
 #
 $dbh        = DBI-&gt;connect( 'dbi:File:' );
 $pg_dbh     = DBI-&gt;connect( ... DBD::pg connect params );
 $mysql_dbh  = DBI-&gt;connect( ... DBD::mysql connect params );
 $pg_sth     = $pg_dbh-&gt;prepare( ... any pg query );
 $pg_sth     = $pg_dbh-&gt;prepare( ... any mysql query );
 #
 $sth=$dbh-&gt;prepare(&quot;
    SELECT * FROM IMPORT(?) AS T1 NATURAL JOIN IMPORT(?) AS T2
 &quot;);
 $sth-&gt;execute( $pg_sth, $mysql_sth );
</pre>
<p><b>RUN()</b></p>
<p>Run SQL statements from a user supplied file. <b>Please Note:</b> this function is experimental, please let me know if you have problems.</p>

<pre> RUN( sql_file )
</pre>
<p>If the file contains non-SELECT statements such as CREATE and INSERT, use the <b>RUN()</b> function with $dbh-&gt;<b>do()</b>. For example, this prepares and executes all of the SQL statements in a file called &quot;populate.sql&quot;:</p>

<pre> $dbh-&gt;do(&quot; CALL RUN( 'populate.sql') &quot;);
</pre>
<p>If the file contains SELECT statements, the <b>RUN()</b> function may be used anywhere a table name may be used, for example, if you have a file called &quot;query.sql&quot; containing &quot;SELECT * FROM Employee&quot;, then these two lines are exactly the same:</p>

<pre> my $sth = $dbh-&gt;prepare(&quot; SELECT * FROM Employee &quot;);
 my $sth = $dbh-&gt;prepare(&quot; SELECT * FROM RUN( 'query.sql' ) &quot;);
</pre>
<p>If the file contains a statement with placeholders, the values for the placeholders can be passed in the call to $sth-&gt;<b>execute()</b> as normal. If the query.sql file contains &quot;SELECT id,name FROM x WHERE id=?&quot;, then these two are the same:</p>

<pre> my $sth = $dbh-&gt;prepare(&quot; SELECT id,name FROM x WHERE id=?&quot;);
 $sth-&gt;execute(64);
 my $sth = $dbh-&gt;prepare(&quot; SELECT * FROM RUN( 'query.sql' ) &quot;);
 $sth-&gt;execute(64);
</pre>
<p><b>Note</b> This function assumes that the SQL statements in the file are separated by a semi-colon+newline combination (/;\n/). If you wish to use different separators or import SQL from a different source, just override the <b>RUN()</b> function with your own user-defined-function.</p> <h3>Further details</h3>
<dl> 
<dt>Integers</dt> 
 
<dt>Reals</dt> 
<dd>Syntax obvious</dd> 
<dt>Strings</dt> 
<dd>Surrounded by either single quotes; some characters need to be escaped with a backslash, in particular the backslash itself (\\), the NULL byte (\0), Line feeds (\n), Carriage return (\r), and the quotes (\'). <p><b>Note:</b> Quoting &quot;Strings&quot; using double quotes are recognized as quoted identifiers (column or table names).</p> </dd> 
<dt>Parameters</dt> 
<dd>Parameters represent scalar values, like Integers, Reals and Strings do. However, their values are read inside <b>Execute()</b> and not inside <b>Prepare()</b>. Parameters are represented by question marks (?).</dd> 
<dt>Identifiers</dt> 
<dd>Identifiers are table or column names. Syntactically they consist of alphabetic characters, followed by an arbitrary number of alphanumeric characters. Identifiers like SELECT, INSERT, INTO, ORDER, BY, WHERE, ... are forbidden and reserved for other tokens. Identifiers are always compared case-insensitively, i.e. &quot;select foo from bar&quot; will be evaluated the same as &quot;SELECT FOO FROM BAR&quot; (&quot;FOO&quot; will be evaluated as &quot;foo&quot;, similar for &quot;BAR&quot;). <p>Since SQL::Statement is internally using lower cased identifiers (unquoted), everytime a wildcard is used, the delivered names of the identifiers are lower cased.</p> </dd>
</dl> <h2>Extending SQL syntax using SQL</h2>
<p>The Supported SQL syntax shown above is the default for SQL::Statement but it can be extended (or contracted) either on-the-fly or on a permanent basis. In other words, you can modify the SQL syntax accepted as valid by the parser and accepted as executable by the executer. There are two methods for extending the syntax - 1) with SQL commands that can be issued directly in SQL::Statement or form a DBD or 2) by subclassing SQL::Parser.</p>
<p>The following SQL commands modify the default SQL syntax:</p>

<pre>  CREATE/DROP FUNCTION
  CREATE/DROP KEYWORD
  CREATE/DROP TYPE
  CREATE/DROP OPERATOR
</pre>
<p>A simple example would be a situation in which you have a table named 'TABLE'. Since table is an ANSI reserved key word, by default SQL::Statement will produce an error when you attempt to create or access it. You could put the table name inside double quotes since quoted identifiers can validly be reserved words, or you could rename the table. If neither of those are options, you would do this:</p>

<pre>  DROP KEYWORD table
</pre>
<p>Once that statement is issued, the parser will no longer object to 'table' as a table name. Careful though, if you drop too many keywords you may confuse the parser, especially keywords like FROM and WHERE that are central to parsing the statement.</p>
<p>In the reverse situation, suppose you want to parse some SQL that defines a column as type BIG_BLOB. Since 'BIG_BLOB' is not a recognized ANSI data type, an error will be produced by default. To make the parser treat it as a valid data type, you do this:</p>

<pre> CREATE TYPE big_blob
</pre>
<p>Keywords and types are case-insensitive.</p>
<p>Suppose you are working with some SQL that contains the <b>cosh()</b> function (an Oracle function for hyperbolic cosine, whatever that is :-). The <b>cosh()</b> function is not currently implemented in SQL::Statement so the parser would die with an error. But you can easily trick the parser into accepting the function:</p>

<pre> CREATE FUNCTION cosh
</pre>
<p>Once the parser has read that CREATE FUNCTION statement, it will no longer object to the use of the <b>cosh()</b> function in SQL statements.</p>
<p>If your only interest is in parsing SQL statements, then &quot;CREATE FUNCTION cosh&quot; is sufficient. But if you actually want to be able to use the <b>cosh()</b> function in executable statements, you need to supply a perl subroutine that performs the <b>cosh()</b> function:</p>

<pre>  CREATE FUNCTION cosh AS perl_subroutine_name
</pre>
<p>The subroutine name can refer to a subroutine in your current script, or to a subroutine in any available package. See SQL::Statement::Functions for details of how to create and load functions.</p>
<p>Functions can be used as predicates in search clauses, for example:</p>

<pre> SELECT * FROM x WHERE c1=7 AND SOUNDEX(c3,'foo') AND c8='bar'
</pre>
<p>In the SQL above, the &quot;SOUNDEX()&quot; function full predicate - it plays the same role as &quot;c1=7 or c8='bar'&quot;.</p>
<p>Functions can also serve as predicate operators. An operator, unlike a full predicate, has something on the left and right sides. An equal sign is an operator, so is LIKE. If you really want to you can get the parser to not accept LIKE as an operator with</p>

<pre> DROP OPERATOR like
</pre>
<p>Or, you can invent your own operator. Suppose you have an operator &quot;REVERSE_OF&quot; that is true if the string on its left side when reversed is equal to the string on the right side:</p>

<pre>  CREATE OPERATOR reverse_of
  SELECT * FROM x WHERE c1=7 AND c3 REVERSE_OF 'foo'
</pre>
<p>The operator could just as well have been written as a function:</p>

<pre>  CREATE FUNCTION reverse_of
  SELECT * FROM x WHERE c1=7 AND REVERSE_OF(c3,'foo')
</pre>
<p>Like functions, if you want to actually execute a user-defined operator as distinct from just parsing it, you need to assign the operator to a perl subroutine. This is done exactly like assigning functions:</p>

<pre>  CREATE OPERATOR reverse_of AS perl_subroutine_name
</pre> <h2>Extending SQL syntax using subclasses</h2>
<p>In addition to using the SQL shown above to modify the parser's behavior, you can also extend the SQL syntax by subclassing SQL::Parser. See SQL::Parser for details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (c) 2005, Jeff Zucker &lt;jzuckerATcpan.org&gt;, all rights reserved. Copyright (c) 2009-2020, Jens Rehsack &lt;rehsackATcpan.org&gt;, all rights reserved.</p>
<p>This document may be freely modified and distributed under the same terms as Perl itself.</p>
