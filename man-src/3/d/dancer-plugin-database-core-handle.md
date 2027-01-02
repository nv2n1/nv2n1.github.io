---
title: "Dancer::Plugin::Database::Core::Handle(3)"
name: "dancer-plugin-database-core-handle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-database-core-handle/"
description: "Dancer::Plugin::Database::Core::Handle – subclassed DBI connection handle"
---

<p>Dancer::Plugin::Database::Core::Handle – subclassed DBI connection handle</p> <h2>DESCRIPTION</h2>
<p>Subclassed DBI connection handle with added convenience features</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your Dancer app:
  database-&gt;quick_insert($tablename, \%data);
  # Updating a record where id = 42:
  database-&gt;quick_update($tablename, { id =&gt; 42 }, { foo =&gt; 'New value' });
  # Fetching a single row quickly in scalar context
  my $employee = database-&gt;quick_select('employees', { id =&gt; $emp_id });
  # Fetching multiple rows in list context - passing an empty hashref to signify
  # no where clause (i.e. return all rows -  so "select * from $table_name"):
  my @all_employees = database-&gt;quick_select('employees', {});
  # count number of male employees
  my $count = database-&gt;quick_count('employees', { gender =&gt; 'male' });</code></pre><h2>Added features</h2>
<p>A &quot;Dancer::Plugin::Database::Handle&quot; object is a subclassed DBI::db DBI database handle, with the following added convenience methods:</p>
<dl> 
<dt>quick_insert</dt> 
<dd> <pre>  database-&gt;quick_insert('mytable', { foo =&gt; 'Bar', baz =&gt; 5 });
    </pre> <p>Given a table name and a hashref of data (where keys are column names, and the values are, well, the values), insert a row in the table.</p> <p>If you need any of the values to be interpolated straight into the SQL, for instance if you need to use a function call like NOW() or similar, then you can provide them as a scalarref:</p>  <pre>  database-&gt;quick_insert('mytable', { foo =&gt; 'Bar', timestamp =&gt; \'NOW()' });
    </pre> <p>Of course, if you do that, you must be careful to avoid SQL injection attacks!</p> </dd> 
<dt>quick_update</dt> 
<dd> <pre>  database-&gt;quick_update('mytable', { id =&gt; 42 }, { foo =&gt; 'Baz' });
    </pre> <p>Given a table name, a hashref describing a where clause and a hashref of changes, update a row.</p> <p>As per quick_insert, if you need any of the values to be interpolated straight in the SQL, for e.g. to use a function call, provide a scalarref:</p>  <pre>  database-&gt;quick_update('mytable', { id =&gt; 42 }, { counter =&gt; \'counter + 1' });
    </pre> <p>Of course, if you do that, you must be careful to avoid SQL injection attacks!</p> </dd> 
<dt>quick_delete</dt> 
<dd> <pre>  database-&gt;quick_delete($table, {  id =&gt; 42 });
    </pre> <p>Given a table name and a hashref to describe the rows which should be deleted (the where clause - see below for further details), delete them.</p> </dd> 
<dt>quick_select</dt> 
<dd> <pre>  my $row  = database-&gt;quick_select($table, { id =&gt; 42 });
  my @rows = database-&gt;quick_select($table, { id =&gt; 42 });
    </pre> <p>Given a table name and a hashref of where clauses (see below for explanation), and an optional hashref of options, returns either the first matching row as a hashref if called in scalar context, or a list of matching rows as hashrefs if called in list context. The third argument is a hashref of options to allow additional control, as documented below. For backwards compatibility, it can also be an arrayref of column names, which acts in the same way as the &quot;columns&quot; option.</p> <p>The options you can provide are:</p> </dd>
</dl> <dl> 
<dt>&quot;columns&quot;</dt> 
<dd>An arrayref of column names to return, if you only want certain columns returned</dd> 
<dt>&quot;order_by&quot;</dt> 
<dd>Specify how the results should be ordered. This option can take various values:</dd>
</dl> <ul> <li>a straight scalar or arrayref sorts by the given column(s):  <pre>    { order_by =&gt; 'foo' }           # equivalent to &quot;ORDER BY foo&quot;
    { order_by =&gt; [ qw(foo bar) ] } # equiv to &quot;ORDER BY foo,bar&quot;
    </pre> </li> <li>a hashref of &quot;order =&quot; column name&gt;, e.g.:  <pre>    { order_by =&gt; { desc =&gt; 'foo' } } # equiv to ORDER BY foo DESC
    { order_by =&gt; [ { desc =&gt; 'foo' }, { asc =&gt; 'bar' } ] }
       # above is equiv to ORDER BY foo DESC, bar ASC
    </pre> </li>
</ul> 
<dl> 
<dt>&quot;limit&quot;</dt> 
<dd>Limit how many records will be returned; equivalent to e.g. &quot;LIMIT 1&quot; in an SQL query. If called in scalar context, an implicit LIMIT 1 will be added to the query anyway, so you needn't add it yourself. <p>An example of using options to control the results you get back:</p>  <pre>    # Get the name &amp; phone number of the 10 highest-paid men:
    database-&gt;quick_select(
        'employees', 
        { gender =&gt; 'male' },
        { order_by =&gt; 'salary', limit =&gt; 10, columns =&gt; [qw(name phone)] }
    );
    </pre> </dd> 
<dt>&quot;offset&quot; number</dt> 
<dd>&quot;Offset&quot; says to skip that many rows before beginning to return rows (postgresql). <p>Example:</p>  <pre>    # Get the name &amp; phone number of the 10 highest-paid men starting from 11th:
    database-&gt;quick_select(
        'employees', 
        { gender =&gt; 'male' },
        { order_by =&gt; 'salary', offset =&gt; 10, limit =&gt; 10, columns =&gt; [qw(name phone)] }
    );
    </pre> </dd>
</dl> 
<dl> 
<dt>quick_lookup</dt> 
<dd> <pre>  my $id  = database-&gt;quick_lookup($table, { email =&gt; $params-&gt;{'email'} }, 'userid' );
    </pre> <p>This is a bit of syntactic sugar when you just want to lookup a specific field, such as when you're converting an email address to a userid (say during a login handler.)</p> <p>This call always returns a single scalar value, not a hashref of the entire row (or partial row) like most of the other methods in this library.</p> <p>Returns undef when there's no matching row or no such field found in the results.</p> </dd> 
<dt>quick_count</dt> 
<dd> <pre>  my $count = database-&gt;quick_count($table,
                                    { email =&gt; $params-&gt;{'email'} });
    </pre> <p>This is syntactic sugar to return a count of all rows which match your parameters, useful for pagination.</p> <p>This call always returns a single scalar value, not a hashref of the entire row (or partial row) like most of the other methods in this library.</p> </dd>
</dl>
<p>All of the convenience methods provided take care to quote table and column names using DBI's &quot;quote_identifier&quot;, and use parameterised queries to avoid SQL injection attacks. See &lt;http://www.bobby-tables.com/&gt; for why this is important, if you're not familiar with it.</p> <h2>WHERE clauses as hashrefs</h2>
<p>&quot;quick_update&quot;, &quot;quick_delete&quot; and &quot;quick_select&quot; take a hashref of WHERE clauses. This is a hashref of field =&gt; 'value', each of which will be included in the WHERE clause used, for instance:</p>

<pre>  { id =&gt; 42 }
</pre>
<p>Will result in an SQL query which would include:</p>

<pre>  WHERE id = 42
</pre>
<p>When more than one field =&gt; value pair is given, they will be ANDed together:</p>

<pre>  { foo =&gt; 'Bar', bar =&gt; 'Baz' }
</pre>
<p>Will result in:</p>

<pre>  WHERE foo = 'Bar' AND bar = 'Baz'
</pre>
<p>(Actually, parameterised queries will be used, with placeholders, so SQL injection attacks will not work, but it's easier to illustrate as though the values were interpolated directly. Don't worry, they're not.)</p>
<p>With the same idea in mind, you can check if a value is NULL with:</p>

<pre>  { foo =&gt; undef }
</pre>
<p>This will be correctly rewritten to &quot;foo IS NULL&quot;.</p>
<p>You can pass an empty hashref if you want all rows, e.g.:</p>

<pre>  database-&gt;quick_select('mytable', {});
</pre>
<p>... is the same as &quot;SELECT * FROM 'mytable'&quot;</p>
<p>If you pass in an arrayref as the value, you can get a set clause as in the following example:</p>

<pre> { foo =&gt; [ 'bar', 'baz', 'quux' ] }
</pre>
<p>... it's the same as &quot;WHERE foo IN ('bar', 'baz', 'quux')&quot;</p>
<p>If you need additional flexibility, you can build fairly complex where clauses by passing a hashref of condition operators and values as the value to the column field key.</p>
<p>Currently recognized operators are:</p>
<dl> 
<dt>'like'</dt> 
<dd> <pre> { foo =&gt; { 'like' =&gt; '%bar%' } }
    </pre> <p>... same as &quot;WHERE foo LIKE '%bar%'&quot;</p> </dd> 
<dt>'ilike'</dt> 
<dd>Postgres-specific - same as 'like', but case-insensitive.</dd> 
<dt>'gt' / 'ge'</dt> 
<dd> <pre> 'greater than' or 'greater or equal to'
  
 { foo =&gt; { 'ge' =&gt; '42' } }
    </pre> <p>... same as &quot;WHERE foo &gt;= '42'&quot;</p> </dd> 
<dt>'lt' / 'le'</dt> 
<dd> <pre> 'less than' or 'less or equal to'
 { foo =&gt; { 'lt' =&gt; '42' } }
    </pre> <p>... same as &quot;WHERE foo &lt; '42'&quot;</p> </dd> 
<dt>'eq' / 'ne' / 'is'</dt> 
<dd> <pre> 'equal' or 'not equal' or 'is'
 { foo =&gt; { 'ne' =&gt; 'bar' } }
    </pre> <p>... same as &quot;WHERE foo != 'bar'&quot;</p> </dd>
</dl>
<p>You can also include a key named 'not' with a true value in the hashref which will (attempt) to negate the other operator(s).</p>

<pre> { foo =&gt; { 'like' =&gt; '%bar%', 'not' =&gt; 1 } }
</pre>
<p>... same as &quot;WHERE foo NOT LIKE '%bar%'&quot;</p>
<p>If you use undef as the value for an operator hashref it will be replaced with 'NULL' in the query.</p>
<p>If that's not flexible enough, you can pass in your own scalar WHERE clause string <b>BUT</b> there's no automatic sanitation on that - if you suffer from a SQL injection attack - don't blame me! Don't forget to use quote()/quote_identifier() on it then.</p> <h2>AUTHOR</h2>
<p>David Precious &quot; &lt;&lt;davidp@preshweb.co.uk &quot;&gt; &gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>See &quot;ACKNOWLEDGEMENTS&quot; in Dancer::Plugin::Database</p> <h2>SEE ALSO</h2>
<p>Dancer::Plugin::Database and Dancer2::Plugin::Database</p>
<p>Dancer and Dancer2</p>
<p>DBI</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 David Precious.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the the Artistic License (2.0). You may obtain a copy of the full license at:</p>
<p>&lt;http://www.perlfoundation.org/artistic_license_2_0&gt;</p>
<p>Any use, modification, and distribution of the Standard or Modified Versions is governed by this Artistic License. By using, modifying or distributing the Package, you accept this license. Do not use, modify, or distribute the Package, if you do not accept this license.</p>
<p>If your Modified Version has been derived from a Modified Version made by someone other than you, you are nevertheless required to ensure that your Modified Version complies with the requirements of this license.</p>
<p>This license does not grant you the right to use any trademark, service mark, tradename, or logo of the Copyright Holder.</p>
<p>This license includes the non-exclusive, worldwide, free-of-charge patent license to make, have made, use, er to sell, sell, import and otherwise transfer the Package with respect to any patent claims licensable by the Copyright Holder that are necessarily infringed by the Package. If you institute patent litigation (including a cross-claim or counterclaim) against any party alleging that the Package constitutes direct or contributory patent infringement, then this Artistic License to you shall terminate on the date that such litigation is filed.</p>
<p>Disclaimer of Warranty: THE PACKAGE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS &quot;AS IS' AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES. THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, OR NON-INFRINGEMENT ARE DISCLAIMED TO THE EXTENT PERMITTED BY YOUR LOCAL LAW. UNLESS REQUIRED BY LAW, NO COPYRIGHT HOLDER OR CONTRIBUTOR WILL BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING IN ANY WAY OUT OF THE USE OF THE PACKAGE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
