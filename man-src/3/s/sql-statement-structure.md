---
title: "SQL::Statement::Structure(3)"
name: "sql-statement-structure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-statement-structure/"
description: "SQL::Statement::Structure – parse and examine structure of SQL queries"
---

<p>SQL::Statement::Structure – parse and examine structure of SQL queries</p> <h2>SYNOPSIS</h2>
<pre><code>    use SQL::Statement;
    my $sql    = "SELECT a FROM b JOIN c WHERE c=? AND e=7 ORDER BY f DESC LIMIT 5,2";
    my $parser = SQL::Parser-&gt;new();
    $parser-&gt;{RaiseError}=1;
    $parser-&gt;{PrintError}=0;
    $parser-&gt;parse("LOAD 'MyLib::MySyntax' ");
    my $stmt = SQL::Statement-&gt;new($sql,$parser);
    printf "Command             %s\n",$stmt-&gt;command;
    printf "Num of Placeholders %s\n",scalar $stmt-&gt;params;
    printf "Columns             %s\n",join( ',', map {$_-&gt;name} $stmt-&gt;column_defs() );
    printf "Tables              %s\n",join( ',', map {$_-&gt;name} $stmt-&gt;tables() );
    printf "Where operator      %s\n",join( ',', $stmt-&gt;where-&gt;op() );
    printf "Limit               %s\n",$stmt-&gt;limit();
    printf "Offset              %s\n",$stmt-&gt;offset();
    # these will work not before $stmt-&gt;execute()
    printf "Order Columns       %s\n",join(',', map {$_-&gt;column} $stmt-&gt;order() );</code></pre><h2>DESCRIPTION</h2>
<p>The SQL::Statement module can be used by itself, without DBI and without a subclass to parse SQL statements and to allow you to examine the structure of the statement (table names, column names, where clause predicates, etc.). It will also execute statements using in-memory tables. That means that you can create and populate some tables, then query them and fetch the results of the queries as well as examine the differences between statement metadata during different phases of prepare, execute, fetch. See the remainder of this document for a description of how to create and modify a parser object and how to use it to parse and examine SQL statements. See SQL::Statement for other uses of the module.</p> <h2><b>Creating a parser object</b></h2>
<p>The parser object only needs to be created once per script. It can then be reused to parse any number of SQL statements. The basic creation of a parser is this:</p>

<pre>    my $parser = SQL::Parser-&gt;new();
</pre>
<p>You can set the error-reporting for the parser the same way you do in DBI:</p>

<pre>    $parser-&gt;{RaiseError}=1;   # turn on die-on-error behaviour
    $parser-&gt;{PrinteError}=1;  # turn on warnings-on-error behaviour
</pre>
<p>As with DBI, RaiseError defaults to 0 (off) and PrintError defaults to 1 (on).</p>
<p>For many purposes, the built-in SQL syntax should be sufficient. However, if you need to, you can change the behaviour of the parser by extending the supported SQL syntax either by loading a file containing definitions; or by issuing SQL commands that modify the way the parser treats types, keywords, functions, and operators.</p>

<pre>    $parser-&gt;parse(&quot;LOAD MyLib::MySyntax&quot;);
    $parser-&gt;parse(&quot;CREATE TYPE myDataType&quot;);
</pre>
<p>See SQL::Statement::Syntax for details of the supported SQL syntax and for methods of extending the syntax.</p> <h2><b>Parsing SQL statements</b></h2>
<p>While you only need to define a new SQL::Parser object once per script, you need to define a new SQL::Statment object once for each statement you want to parse.</p>

<pre>    my $stmt = SQL::Statement-&gt;new($sql, $parser);
</pre>
<p>The call to <b>new()</b> takes two arguments - the SQL string you want to parse, and the SQL::Parser object you previously created. The call to new is the equivalent of a DBI call to <b>prepare()</b> - it parses the SQL into a structure but does not attempt to execute the SQL unless you explicitly call <b>execute()</b>.</p> <h2>Examining the structure of SQL statements</h2>
<p>The following methods can be used to obtain information about a query:</p> <h3><b>command</b></h3>
<p>Returns the SQL command. See SQL::Statement::Syntax for supported command. Example:</p>

<pre>    my $command = $stmt-&gt;command();
</pre> <h3><b>column definitions</b></h3>
<pre>    my $numColumns = $stmt-&gt;column_defs();  # Scalar context
    my @columnList = $stmt-&gt;column_defs();  # Array context
    my($col1, $col2) = ($stmt-&gt;column_defs(0), $stmt-&gt;column_defs(1));
</pre>
<p>This method is used to retrieve column lists. The meaning depends on the query command:</p>

<pre>    SELECT $col1, $col2, ... $colN FROM $table WHERE ...
    UPDATE $table SET $col1 = $val1, $col2 = $val2, ...
        $colN = $valN WHERE ...
    INSERT INTO $table ($col1, $col2, ..., $colN) VALUES (...)
</pre>
<p>When used without arguments, the method returns a list of the columns $col1, $col2, ..., $colN, you may alternatively use a column number as argument. Note that the column list may be empty as in</p>

<pre>    INSERT INTO $table VALUES (...)
</pre>
<p>and in <i>CREATE</i> or <i>DROP</i> statements.</p>
<p>But what does &quot;returning a column&quot; mean? It is returning an &quot;SQL::Statement::Util::Column&quot; instance, a class that implements the methods &quot;table&quot; and &quot;name&quot;, both returning the respective scalar. For example, consider the following statements:</p>

<pre>    INSERT INTO foo (bar) VALUES (1)
    SELECT bar FROM foo WHERE ...
    SELECT foo.bar FROM foo WHERE ...
</pre>
<p>In all these cases exactly one column instance would be returned with</p>

<pre>    $col-&gt;name() eq 'bar'
    $col-&gt;table() eq 'foo'
</pre> <h3><b>tables</b></h3>
<pre>    my $tableNum = $stmt-&gt;tables();  # Scalar context
    my @tables = $stmt-&gt;tables();    # Array context
    my($table1, $table2) = ($stmt-&gt;tables(0), $stmt-&gt;tables(1));
</pre>
<p>Similar to &quot;columns&quot;, this method returns instances of &quot;SQL::Statement::Table&quot;. For <i>UPDATE</i>, <i>DELETE</i>, <i>INSERT</i>, <i>CREATE</i> and <i>DROP</i>, a single table will always be returned. <i>SELECT</i> statements can return more than one table, in case of joins. Table objects offer a single method, &quot;name&quot; which returns the table name.</p> <h3><b>params</b></h3>
<pre>    my $paramNum = $stmt-&gt;params();  # Scalar context
    my @params = $stmt-&gt;params();    # Array context
    my($p1, $p2) = ($stmt-&gt;params(0), $stmt-&gt;params(1));
</pre>
<p>The &quot;params&quot; method returns information about the input parameters used in a statement. For example, consider the following:</p>

<pre>    INSERT INTO foo VALUES (?, ?)
</pre>
<p>This would return two instances of &quot;SQL::Statement::Param&quot;. Param objects implement a single method, &quot;$param-&quot;<b>num()</b>&gt;, which retrieves the parameter number. (0 and 1, in the above example). As of now, not very useful ... :-)</p> <h3><b>row_values</b></h3>
<pre>    my $rowValueNum = $stmt-&gt;row_values(); # Scalar context
    my @rowValues = $stmt-&gt;row_values(0);  # Array context
    my($rval1, $rval2) = ($stmt-&gt;row_values(0,0),
                          $stmt-&gt;row_values(0,1));
</pre>
<p>This method is used for statements like</p>

<pre>    UPDATE $table SET $col1 = $val1, $col2 = $val2, ...
        $colN = $valN WHERE ...
    INSERT INTO $table (...) VALUES ($val1, $val2, ..., $valN),
                                    ($val1, $val2, ..., $valN)
</pre>
<p>to read the values $val1, $val2, ... $valN. It returns (lists of) scalar values or &quot;SQL::Statement::Param&quot; instances.</p> <h3><b>order</b></h3>
<pre>    my $orderNum = $stmt-&gt;order();   # Scalar context
    my @order = $stmt-&gt;order();      # Array context
    my($o1, $o2) = ($stmt-&gt;order(0), $stmt-&gt;order(1));
</pre>
<p>In <i>SELECT</i> statements you can use this for looking at the ORDER clause. Example:</p>

<pre>    SELECT * FROM FOO ORDER BY id DESC, name
</pre>
<p>In this case, &quot;order&quot; could return 2 instances of &quot;SQL::Statement::Order&quot;. You can use the methods &quot;$o-&gt;table()&quot;, &quot;$o-&gt;column()&quot;, &quot;$o-&gt;direction()&quot; and &quot;$o-&gt;desc()&quot; to examine the order object.</p> <h3><b>limit</b></h3>
<pre>    my $limit = $stmt-&gt;limit();
</pre>
<p>In a SELECT statement you can use a &quot;LIMIT&quot; clause to implement cursoring:</p>

<pre>    SELECT * FROM FOO LIMIT 5
    SELECT * FROM FOO LIMIT 5, 5
    SELECT * FROM FOO LIMIT 10, 5
</pre>
<p>These three statements would retrieve the rows 0..4, 5..9, 10..14 of the table FOO, respectively. If no &quot;LIMIT&quot; clause is used, then the method &quot;$stmt-&gt;limit&quot; returns undef. Otherwise it returns the limit number (the maximum number of rows) from the statement (5 or 10 for the statements above).</p> <h3><b>offset</b></h3>
<pre>    my $offset = $stmt-&gt;offset();
</pre>
<p>If no &quot;LIMIT&quot; clause is used, then the method &quot;$stmt-&gt;limit&quot; returns <i>undef</i>. Otherwise it returns the offset number (the index of the first row to be included in the limit clause).</p> <h3><b>where_hash</b></h3>
<pre>    my $where_hash = $stmt-&gt;where_hash();
</pre>
<p>To manually evaluate the <i>WHERE</i> clause, fetch the topmost where clause node with the &quot;where_hash&quot; method. Then evaluate the left-hand and right-hand side of the operation, perhaps recursively. Once that is done, apply the operator and finally negate the result, if required.</p>
<p>The where clause nodes have (up to) 4 attributes:</p>
<dl> 
<dt>op</dt> 
<dd>contains the operator, one of &quot;AND&quot;, &quot;OR&quot;, &quot;=&quot;, &quot;&lt;&gt;&quot;, &quot;&gt;=&quot;, &quot;&gt;&quot;, &quot;&lt;=&quot;, &quot;&lt;&quot;, &quot;LIKE&quot;, &quot;CLIKE&quot;, &quot;IS&quot;, &quot;IN&quot;, &quot;BETWEEN&quot; or a user defined operator, if any.</dd> 
<dt>arg1</dt> 
<dd>contains the left-hand side of the operator. This can be a scalar value, a hash containing column or function definition, a parameter definition (hash has attribute &quot;type&quot; defined) or another operation (hash has attribute &quot;op&quot; defined).</dd> 
<dt>arg2</dt> 
<dd>contains the right-hand side of the operator. This can be a scalar value, a hash containing column or function definition, a parameter definition (hash has attribute &quot;type&quot; defined) or another operation (hash has attribute &quot;op&quot; defined).</dd> 
<dt>neg</dt> 
<dd>contains a TRUE value, if the operation result must be negated after evaluation.</dd>
</dl>
<p>To illustrate the above, consider the following WHERE clause:</p>

<pre>    WHERE NOT (id &gt; 2 AND name = 'joe') OR name IS NULL
</pre>
<p>We can represent this clause by the following tree:</p>

<pre>              (id &gt; 2)   (name = 'joe')
                     \   /
          NOT         AND
                         \      (name IS NULL)
                          \    /
                            OR
</pre>
<p>Thus the WHERE clause would return an SQL::Statement::Op instance with the <b>op()</b> field set to 'OR'. The <b>arg2()</b> field would return another SQL::Statement::Op instance with <b>arg1()</b> being the SQL::Statement::Column instance representing id, the <b>arg2()</b> field containing the value undef (NULL) and the <b>op()</b> field being 'IS'.</p>
<p>The <b>arg1()</b> field of the topmost Op instance would return an Op instance with <b>op()</b> eq 'AND' and <b>neg()</b> returning TRUE. The <b>arg1()</b> and <b>arg2()</b> fields would be Op's representing &quot;id &gt; 2&quot; and &quot;name = 'joe'&quot;.</p>
<p>Of course there's a ready-for-use method for WHERE clause evaluation:</p>
<p>The WHERE clause evaluation depends on an object being used for fetching parameter and column values. Usually this can be an SQL::Statement::RAM::Table object or SQL::Eval object, but in fact it can be any object that supplies the methods</p>

<pre>    $val = $eval-&gt;param($paramNum);
    $val = $eval-&gt;column($table, $column);
</pre>
<p>Once you have such an object, you can call eval_where;</p>

<pre>    $match = $stmt-&gt;eval_where($eval);
</pre> <h3><b>where</b></h3>
<pre>    my $where = $stmt-&gt;where();
</pre>
<p>This method is used to examine the syntax tree of the &quot;WHERE&quot; clause. It returns <i>undef</i> (if no &quot;WHERE&quot; clause was used) or an instance of SQL::Statement::Term.</p>
<p>The where clause is evaluated automatically on the current selected row of the table currently worked on when it's &quot;value()&quot; method is invoked.</p>
<p>&quot;SQL::Statement&quot; creates the object tree for where clause evaluation directly after successfully parsing a statement from the given &quot;where_clause&quot;, if any.</p> <h2>Executing and fetching data from SQL statements</h2> <h3>execute</h3>
<p>When called from a DBD or other subclass of SQL::Statement, the <b>execute()</b> method will be executed against whatever data-source (persistent storage) is supplied by the DBD or the subclass (e.g. CSV files for DBD::CSV, or BerkeleyDB for DBD::DBM). If you are using SQL::Statement directly rather than as a subclass, you can call the <b>execute()</b> method and the statements will be <b>executed()</b> using temporary in-memory tables. When used directly, like that, you need to create a cache hashref and pass it as the first argument to execute:</p>

<pre>  my $cache  = {};
  my $parser = SQL::Parser-&gt;new();
  my $stmt   = SQL::Statement-&gt;new('CREATE TABLE x (id INT)',$parser);
  $stmt-&gt;execute( $cache );
</pre>
<p>If you are using a statement with placeholders, those can be passed to execute after the $cache:</p>

<pre>  $stmt      = SQL::Statement-&gt;new('INSERT INTO y VALUES(?,?)',$parser);
  $stmt-&gt;execute( $cache, 7, 'foo' );
</pre> <h3>fetch</h3>
<p>Only a single &quot;fetch()&quot; method is provided - it returns a single row of data as an arrayref. Use a loop to fetch all rows:</p>

<pre> while (my $row = $stmt-&gt;fetch()) {
     # ...
 }
</pre> <h3>an example of executing and fetching</h3>
<pre> #!/usr/bin/perl -w
 use strict;
 use SQL::Statement;
 my $cache={};
 my $parser = SQL::Parser-&gt;new();
 for my $sql(split /\n/,
 &quot;  CREATE TABLE a (b INT)
    INSERT INTO a VALUES(1)
    INSERT INTO a VALUES(2)
    SELECT MAX(b) FROM a  &quot;
 )
 {
    $stmt = SQL::Statement-&gt;new($sql,$parser);
    $stmt-&gt;execute($cache);
    next unless $stmt-&gt;command eq 'SELECT';
    while (my $row=$stmt-&gt;fetch)
    {
        print &quot;@$row\n&quot;;
    }
 }
 __END__
</pre> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (c) 2005, Jeff Zucker &lt;jzuckerATcpan.org&gt;, all rights reserved. Copyright (c) 2009-2020, Jens Rehsack &lt;rehsackATcpan.org&gt;, all rights reserved.</p>
<p>This document may be freely modified and distributed under the same terms as Perl itself.</p>
