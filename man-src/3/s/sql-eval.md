---
title: "SQL::Eval(3)"
name: "sql-eval"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-eval/"
description: "SQL::Eval – Base for deriving evaluation objects for SQL::Statement"
---

<p>SQL::Eval – Base for deriving evaluation objects for SQL::Statement</p> <h2>SYNOPSIS</h2>
<pre><code>    require SQL::Statement;
    require SQL::Eval;
    # Create an SQL statement; use a concrete subclass of
    # SQL::Statement
    my $stmt = MyStatement-&gt;new("SELECT * FROM foo, bar",
                                SQL::Parser-&gt;new('Ansi'));
    # Get an eval object by calling open_tables; this
    # will call MyStatement::open_table
    my $eval = $stmt-&gt;open_tables($data);
    # Set parameter 0 to 'Van Gogh'
    $eval-&gt;param(0, 'Van Gogh');
    # Get parameter 2
    my $param = $eval-&gt;param(2);
    # Get the SQL::Eval::Table object referring the 'foo' table
    my $fooTable = $eval-&gt;table('foo');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements two classes that can be used for deriving subclasses to evaluate SQL::Statement objects. The SQL::Eval object can be thought as an abstract state engine for executing SQL queries and the SQL::Eval::Table object is a table abstraction. It implements methods for fetching or storing rows, retrieving column names and numbers and so on. See the &quot;test.pl&quot; script as an example for implementing a subclass.</p>
<p>While reading on, keep in mind that these are abstract classes, you *must* implement at least some of the methods described below. In addition, you need not derive from SQL::Eval or SQL::Eval::Table, you just need to implement the method interface.</p>
<p>All methods throw a Perl exception in case of errors.</p> <h3>Method interface of SQL::Eval</h3>
<dl> 
<dt>new</dt> 
<dd>Constructor; use it like this:  <pre>    $eval = SQL::Eval-&gt;new(\%attr);
    </pre> <p>Blesses the hash ref \%attr into the SQL::Eval class (or a subclass).</p> </dd> 
<dt>param</dt> 
<dd>Used for getting or setting input parameters, as in the SQL query  <pre>    INSERT INTO foo VALUES (?, ?);
    </pre> <p>Example:</p>  <pre>    $eval-&gt;param(0, $val);        # Set parameter 0
    $eval-&gt;param(0);              # Get parameter 0
    </pre> </dd> 
<dt>params</dt> 
<dd>Used for getting or setting the complete array of input parameters. Example:  <pre>    $eval-&gt;params($params);       # Set the array
    $eval-&gt;params();              # Get the array
    </pre> </dd> 
<dt>table</dt> 
<dd>Returns or sets a table object. Example:  <pre>    $eval-&gt;table('foo', $fooTable);  # Set the 'foo' table object
    $eval-&gt;table('foo');             # Return the 'foo' table object
    </pre> </dd> 
<dt>column</dt> 
<dd>Return the value of a column with a given name; example:  <pre>    $col = $eval-&gt;column('foo', 'id');  # Return the 'id' column of
                                        # the current row in the
                                        # 'foo' table
    </pre> <p>This is equivalent to and a shorthand for</p>  <pre>    $col = $eval-&gt;table('foo')-&gt;column('id');
    </pre> </dd> 
<dt>_gen_access_fastpath</dt> 
<dd>Return a subroutine reference for fast accessing columns for read-only access. This routine simply returns the &quot;_gen_access_fastpath&quot; of the referenced table.</dd>
</dl> <h3>Method interface of SQL::Eval::Table</h3>
<dl> 
<dt>new</dt> 
<dd>Constructor; use it like this:  <pre>    $eval = SQL::Eval::Table-&gt;new(\%attr);
    </pre> <p>Blesses the hash ref \%attr into the SQL::Eval::Table class (or a subclass).</p> <p>The following attributes are used by &quot;SQL::Eval::Table&quot;:</p> </dd>
</dl> <dl> 
<dt>col_names</dt> 
<dd>Array reference containing the names of the columns in order they appear in the table. This attribute <b>must</b> be provided by the derived class.</dd> 
<dt>col_nums</dt> 
<dd>Hash reference containing the column names as keys and the column indexes as values. If this is omitted (does not exist), it will be created from &quot;col_names&quot;.</dd> 
<dt>capabilities</dt> 
<dd>Hash reference containing additional capabilities.</dd> 
<dt>_gen_access_fastpath</dt> 
<dd>Return a subroutine reference for fast accessing columns for read-only access. When the instantiated object does not provide own methods for &quot;column&quot; and &quot;column_num&quot; a subroutine reference is returned which directly access the internal data structures. For all other cases a subroutine directly calling &quot;$self-&gt;column($_[0])&quot; is returned.</dd>
</dl> 
<dl> 
<dt>row</dt> 
<dd>Used to get the current row as an array ref. Do not confuse getting the current row with the fetch_row method! In fact this method is valid only after a successful &quot;$table-&gt;fetchrow()&quot;. Example:  <pre>    $row = $table-&gt;row();
    </pre> </dd> 
<dt>column</dt> 
<dd>Get the column with a given name in the current row. Valid only after a successful &quot;$table-&gt;fetchrow()&quot;. Example:  <pre>    $col = $table-&gt;column($colName);
    </pre> </dd> 
<dt>column_num</dt> 
<dd>Return the number of the given column name. Column numbers start with 0. Returns undef, if a column name is not defined, so that you can use this for verifying column names. Example:  <pre>    $colNum = $table-&gt;column_num($colNum);
    </pre> </dd> 
<dt>col_nums</dt> 
<dd>Returns an hash ref of column names with the column names as keys and the column indexes as the values.</dd> 
<dt>col_names</dt> 
<dd>Returns an array ref of column names ordered by their index within the table.</dd> 
<dt>capability</dt> 
<dd>Returns a boolean value whether the table has the specified capability or not. This method might be overridden by derived classes, but ensure that in that case the parent capability method is called when the derived class does not handle the requested capability. <p>The following capabilities are used (and requested) by SQL::Statement:</p> </dd>
</dl> <dl> 
<dt>update_one_row</dt> 
<dd>Defines whether the table is able to update one single row. This capability is used for backward compatibility and might have (depending on table implementation) several limitations. Please carefully study the documentation of the table or ask the author of the table, if this information is not provided. <p>This capability is evaluated automatically on first request and must not be handled by any derived classes.</p> </dd> 
<dt>update_specific_row</dt> 
<dd>Defines if the table is able to update one single row, but keeps the original content of the row to update. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd> 
<dt>update_current_row</dt> 
<dd>Defines if the table is able to update the currently touched row. This capability requires the capability of &quot;inplace_update&quot;. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd> 
<dt>rowwise_update</dt> 
<dd>Defines if the table is able to do row-wise updates which means one of &quot;update_one_row&quot;, &quot;update_specific_row&quot; or &quot;update_current_row&quot;. The &quot;update_current_row&quot; is only evaluated if the table has the &quot;inplace_update&quot; capability. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd> 
<dt>inplace_update</dt> 
<dd>Defines if an update of a row has side effects (capability is not available) or can be done without harming any other currently running task on the table. <p>Example: The table storage is using a hash on the &quot;PRIMARY KEY&quot; of the table. Real perl hashes do not care when an item is updated while the hash is traversed using &quot;each&quot;. &quot;SDBM_File&quot; 1.06 has a bug, which does not adjust the traversal pointer when an item is deleted.</p> <p>&quot;SQL::Statement::RAM::Table&quot; recognizes such situations and adjusts the traversal pointer.</p> <p>This might not be possible for all implementations which can update single rows.</p> <p>This capability could be provided by a derived class only.</p> </dd> 
<dt>delete_one_row</dt> 
<dd>Defines whether the table can delete one single row by it's content or not. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd> 
<dt>delete_current_row</dt> 
<dd>Defines whether a table can delete the current traversed row or not. This capability requires the &quot;inplace_delete&quot; capability. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd> 
<dt>rowwise_delete</dt> 
<dd>Defines if any row-wise delete operation is provided by the table. &quot;row-wise&quot; delete capabilities are &quot;delete_one_row&quot; and &quot;delete_current_row&quot;. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd> 
<dt>inplace_delete</dt> 
<dd>Defines if the deletion of a row has side effects (capability is not available) or can be done without harming any other currently running task on the table. <p>This capability should be provided by a derived class only.</p> </dd> 
<dt>insert_new_row</dt> 
<dd>Defines if a table can easily insert a new row without need to seek or truncate. This capability is provided by defining the table class method &quot;insert_new_row&quot;. <p>This capability is evaluated automatically on first request and must not be handled by derived classes.</p> </dd>
</dl> <p>If the capabilities <i>rowwise_update</i> and <i>insert_new_row</i> are provided, the table primitive &quot;push_row&quot; is not required anymore and may be omitted.</p> <p>The above methods are implemented by SQL::Eval::Table. The following methods are not, so that they *must* be implemented by the subclass. See the &quot;DBD::DBM::Table&quot; or &quot;DBD::CSV::Table&quot; for example.</p>
<dl> 
<dt>drop</dt> 
<dd>Drops the table. All resources allocated by the table must be released after &quot;$table-&quot;drop($data)&gt;.</dd> 
<dt>fetch_row</dt> 
<dd>Fetches the next row from the table. Returns &quot;undef&quot;, if the last row was already fetched. The argument $data is for private use of the subclass. Example:  <pre>    $row = $table-&gt;fetch_row($data);
    </pre> <p>Note, that you may use</p>  <pre>    $row = $table-&gt;row();
    </pre> <p>for retrieving the same row again, until the next call of &quot;fetch_row&quot;.</p> <p>&quot;SQL::Statement&quot; requires that the last fetched row is available again and again via &quot;$table-&quot;<b>row()</b>&gt;.</p> </dd> 
<dt>push_row</dt> 
<dd>As fetch_row except for storing rows. Example:  <pre>    $table-&gt;push_row($data, $row);
    </pre> </dd> 
<dt>push_names</dt> 
<dd>Used by the <i>CREATE TABLE</i> statement to set the column names of the new table. Receives an array ref of names. Example:  <pre>    $table-&gt;push_names($data, $names);
    </pre> </dd> 
<dt>seek</dt> 
<dd>Similar to the seek method of a filehandle; used for setting the number of the next row being written. Example:  <pre>    $table-&gt;seek($data, $whence, $rowNum);
    </pre> <p>Actually the current implementation only uses &quot;seek($data, 0, 0)&quot; (first row) and &quot;seek($data, 2, 0)&quot; (beyond last row, end of file).</p> </dd> 
<dt>truncate</dt> 
<dd>Truncates a table after the current row. Example:  <pre>    $table-&gt;truncate($data);
    </pre> </dd>
</dl> <h2>INTERNALS</h2>
<p>The current implementation is quite simple: An SQL::Eval object is an hash ref with only two attributes. The &quot;params&quot; attribute is an array ref of parameters. The &quot;tables&quot; attribute is an hash ref of table names (keys) and table objects (values).</p>
<p>SQL::Eval::Table instances are implemented as hash refs. Attributes used are &quot;row&quot; (the array ref of the current row), &quot;col_nums&quot; (an hash ref of column names as keys and column numbers as values) and &quot;col_names&quot;, an array ref of column names with the column numbers as indexes.</p> <h2>MULTITHREADING</h2>
<p>All methods are working with instance-local data only, thus the module is reentrant and thread safe, if you either do not share handles between threads or grant serialized use.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-sql-statement at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SQL-Statement&gt;. I will be notified, and then you will automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SQL::Eval
    perldoc SQL::Statement
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SQL-Statement&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/SQL-Statement&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/s/SQL-Statement&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/SQL-Statement/&gt;</p> </li>
</ul> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Written by Jochen Wiedmann and currently maintained by Jens Rehsack.</p>
<p>This module is Copyright (C) 1998 by</p>

<pre>    Jochen Wiedmann
    Am Eisteich 9
    72555 Metzingen
    Germany
    Email: joe@ispsoft.de
    Phone: +49 7123 14887
</pre>
<p>and Copyright (C) 2009, 2017 by</p>

<pre>     Jens Rehsack &lt; rehsackATcpan.org&gt;
</pre>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p><b>SQL::Statement</b>(3)</p>
