---
title: "DBD::SQLite::VirtualTable(3)"
name: "dbd-sqlite-virtualtable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sqlite-virtualtable/"
description: "DBD::SQLite::VirtualTable – SQLite virtual tables implemented in Perl"
---

<p>DBD::SQLite::VirtualTable -- SQLite virtual tables implemented in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  # register the virtual table module within sqlite
  $dbh-&gt;sqlite_create_module(mod_name =&gt; "DBD::SQLite::VirtualTable::Subclass");
  # create a virtual table
  $dbh-&gt;do("CREATE VIRTUAL TABLE vtbl USING mod_name(arg1, arg2, ...)")
  # use it as any regular table
  my $sth = $dbh-&gt;prepare("SELECT * FROM vtbl WHERE ...");</code></pre><p>Note : VirtualTable subclasses or instances are not called directly from Perl code; everything happens indirectly through SQL statements within SQLite.</p><h2>DESCRIPTION</h2>
<p>This module is an abstract class for implementing SQLite virtual tables, written in Perl. Such tables look like regular tables, and are accessed through regular SQL instructions and regular DBI API; but the implementation is done through hidden calls to a Perl class. This is the same idea as Perl's tied variables, but at the SQLite level.</p>
<p>The current abstract class cannot be used directly, so the synopsis above is just to give a general idea. Concrete, usable classes bundled with the present distribution are :</p>
<ul> <li>DBD::SQLite::VirtualTable::FileContent : implements a virtual column that exposes file contents. This is especially useful in conjunction with a fulltext index; see DBD::SQLite::Fulltext_search.</li> <li>DBD::SQLite::VirtualTable::PerlData : binds to a Perl array within the Perl program. This can be used for simple import/export operations, for debugging purposes, for joining data from different sources, etc.</li>
</ul>
<p>Other Perl virtual tables may also be published separately on CPAN.</p>
<p>The following chapters document the structure of the abstract class and explain how to write new subclasses; this is meant for <b>module authors</b>, not for end users. If you just need to use a virtual table module, refer to that module's documentation.</p> <h2>ARCHITECTURE</h2> <h3>Classes</h3>
<p>A virtual table module for SQLite is implemented through a pair of classes :</p>
<ul> <li>the <b>table</b> class implements methods for creating or connecting a virtual table, for destroying it, for opening new searches, etc.</li> <li>the <b>cursor</b> class implements methods for performing a specific SQL statement</li>
</ul> <h3>Methods</h3>
<p>Most methods in both classes are not called directly from Perl code : instead, they are callbacks, called from the sqlite kernel. Following common Perl conventions, such methods have names in uppercase.</p> <h2>TABLE METHODS</h2> <h3>Class methods for registering the module</h3>
<p><i>CREATE_MODULE</i></p>

<pre>  $class-&gt;CREATE_MODULE($sqlite_module_name);
</pre>
<p>Called when the client code invokes</p>

<pre>  $dbh-&gt;sqlite_create_module($sqlite_module_name =&gt; $class);
</pre>
<p>The default implementation is empty.</p>
<p><i>DESTROY_MODULE</i></p>

<pre>  $class-&gt;DESTROY_MODULE();
</pre>
<p>Called automatically when the database handle is disconnected. The default implementation is empty.</p> <h3>Class methods for creating a vtable instance</h3>
<p><i>CREATE</i></p>

<pre>  $class-&gt;CREATE($dbh_ref, $module_name, $db_name, $vtab_name, @args);
</pre>
<p>Called when sqlite receives a statement</p>

<pre>  CREATE VIRTUAL TABLE $db_name.$vtab_name USING $module_name(@args)
</pre>
<p>The default implementation just calls &quot;NEW&quot;.</p>
<p><i>CONNECT</i></p>

<pre>  $class-&gt;CONNECT($dbh_ref, $module_name, $db_name, $vtab_name, @args);
</pre>
<p>Called when attempting to access a virtual table that had been created during previous database connection. The creation arguments were stored within the sqlite database and are passed again to the CONNECT method.</p>
<p>The default implementation just calls &quot;NEW&quot;.</p>
<p><i>_PREPARE_SELF</i></p>

<pre>  $class-&gt;_PREPARE_SELF($dbh_ref, $module_name, $db_name, $vtab_name, @args);
</pre>
<p>Prepares the datastructure for a virtual table instance. @args is <br/> just the collection of strings (comma-separated) that were given <br/> within the &quot;CREATE VIRTUAL TABLE&quot; statement; each subclass should <br/> decide what to do with this information,</p>
<p>The method parses @args to differentiate between <i>options</i> (strings of shape $key=$value or $key=&quot;$value&quot;, stored in &quot;$self-&gt;{options}&quot;), and <i>columns</i> (other @args, stored in &quot;$self-&gt;{columns}&quot;). It creates a hashref with the following fields :</p>
<dl> 
<dt>&quot;dbh_ref&quot;</dt> 
<dd>a weak reference to the $dbh database handle (see Scalar::Util for an explanation of weak references).</dd> 
<dt>&quot;module_name&quot;</dt> 
<dd>name of the module as declared to sqlite (not to be confounded with the Perl class name).</dd> 
<dt>&quot;db_name&quot;</dt> 
<dd>name of the database (usuallly 'main' or 'temp'), but it may also be an attached database</dd> 
<dt>&quot;vtab_name&quot;</dt> 
<dd>name of the virtual table</dd> 
<dt>&quot;columns&quot;</dt> 
<dd>arrayref of column declarations</dd> 
<dt>&quot;options&quot;</dt> 
<dd>hashref of option declarations</dd>
</dl>
<p>This method should not be redefined, since it performs general work which is supposed to be useful for all subclasses. Instead, subclasses may override the &quot;NEW&quot; method.</p>
<p><i>NEW</i></p>

<pre>  $class-&gt;NEW($dbh_ref, $module_name, $db_name, $vtab_name, @args);
</pre>
<p>Instantiates a virtual table.</p> <h3>Instance methods called from the sqlite kernel</h3>
<p><i>DROP</i></p>
<p>Called whenever a virtual table is destroyed from the database through the &quot;DROP TABLE&quot; SQL instruction.</p>
<p>Just after the DROP() call, the Perl instance will be destroyed (and will therefore automatically call the DESTROY() method if such a method is present).</p>
<p>The default implementation for DROP is empty.</p>
<p><b>Note</b> : this corresponds to the &quot;xDestroy&quot; method in the SQLite documentation; here it was not named &quot;DESTROY&quot;, to avoid any confusion with the standard Perl method &quot;DESTROY&quot; for object destruction.</p>
<p><i>DISCONNECT</i></p>
<p>Called for every virtual table just before the database handle is disconnected.</p>
<p>Just after the DISCONNECT() call, the Perl instance will be destroyed (and will therefore automatically call the DESTROY() method if such a method is present).</p>
<p>The default implementation for DISCONNECT is empty.</p>
<p><i>VTAB_TO_DECLARE</i></p>
<p>This method is called automatically just after &quot;CREATE&quot; or &quot;CONNECT&quot;, to register the columns of the virtual table within the sqlite kernel. The method should return a string containing a SQL &quot;CREATE TABLE&quot; statement; but only the column declaration parts will be considered. Columns may be declared with the special keyword &quot;HIDDEN&quot;, which means that they are used internally for the the virtual table implementation, and are not visible to users -- see &lt;http://sqlite.org/c3ref/declare_vtab.html&gt; and &lt;http://www.sqlite.org/vtab.html#hiddencol&gt; for detailed explanations.</p>
<p>The default implementation returns:</p>

<pre>  CREATE TABLE $self-&gt;{vtab_name}(@{$self-&gt;{columns}})
</pre>
<p><i>BEST_INDEX</i></p>

<pre>  my $index_info = $vtab-&gt;BEST_INDEX($constraints, $order_by)
</pre>
<p>This is the most complex method to redefined in subclasses. This method will be called at the beginning of a new query on the virtual table; the job of the method is to assemble some information that will be used</p>
<dl> 
<dt>a)</dt> 
<dd>by the sqlite kernel to decide about the best search strategy</dd> 
<dt>b)</dt> 
<dd>by the cursor &quot;FILTER&quot; method to produce the desired subset of rows from the virtual table.</dd>
</dl>
<p>By calling this method, the SQLite core is saying to the virtual table that it needs to access some subset of the rows in the virtual table and it wants to know the most efficient way to do that access. The &quot;BEST_INDEX&quot; method replies with information that the SQLite core can then use to conduct an efficient search of the virtual table.</p>
<p>The method takes as input a list of $constraints and a list of $order_by instructions. It returns a hashref of indexing properties, described below; furthermore, the method also adds supplementary information within the input $constraints. Detailed explanations are given in &lt;http://sqlite.org/vtab.html#xbestindex&gt;.</p>
<p>Input constraints</p>
<p>Elements of the $constraints arrayref correspond to specific clauses of the &quot;WHERE ...&quot; part of the SQL query. Each constraint is a hashref with keys :</p>
<dl> 
<dt>&quot;col&quot;</dt> 
<dd>the integer index of the column on the left-hand side of the constraint</dd> 
<dt>&quot;op&quot;</dt> 
<dd>the comparison operator, expressed as string containing '=', '&gt;', '&gt;=', '&lt;', '&lt;=' or 'MATCH'.</dd> 
<dt>&quot;usable&quot;</dt> 
<dd>a boolean indicating if that constraint is usable; some constraints might not be usable because of the way tables are ordered in a join.</dd>
</dl>
<p>The $constraints arrayref is used both for input and for output. While iterating over the array, the method should add the following keys into usable constraints :</p>
<dl> 
<dt>&quot;argvIndex&quot;</dt> 
<dd>An index into the @values array that will be passed to the cursor's &quot;FILTER&quot; method. In other words, if the current constraint corresponds to the SQL fragment &quot;WHERE ... AND foo &lt; 123 ...&quot;, and the corresponding &quot;argvIndex&quot; takes value 5, this means that the &quot;FILTER&quot; method will receive 123 in $values[5].</dd> 
<dt>&quot;omit&quot;</dt> 
<dd>A boolean telling to the sqlite core that it can safely omit to double check that constraint before returning the resultset to the calling program; this means that the FILTER method has fulfilled the filtering job on that constraint and there is no need to do any further checking.</dd>
</dl>
<p>The &quot;BEST_INDEX&quot; method will not necessarily receive all constraints from the SQL &quot;WHERE&quot; clause : for example a constraint like &quot;col1 &lt; col2 + col3&quot; cannot be handled at this level. Furthemore, the &quot;BEST_INDEX&quot; might decide to ignore some of the received constraints. This is why a second pass over the results will be performed by the sqlite core.</p>
<p>&quot;order_by&quot; input information</p>
<p>The $order_by arrayref corresponds to the &quot;ORDER BY&quot; clauses in the SQL query. Each entry is a hashref with keys :</p>
<dl> 
<dt>&quot;col&quot;</dt> 
<dd>the integer index of the column being ordered</dd> 
<dt>&quot;desc&quot;</dt> 
<dd>a boolean telling of the ordering is DESCending or ascending</dd>
</dl>
<p>This information could be used by some subclasses for optimizing the query strategfy; but usually the sqlite core will perform another sorting pass once all results are gathered.</p>
<p>Hashref information returned by BEST_INDEX</p>
<p>The method should return a hashref with the following keys :</p>
<dl> 
<dt>&quot;idxNum&quot;</dt> 
<dd>An arbitrary integer associated with that index; this information will be passed back to &quot;FILTER&quot;.</dd> 
<dt>&quot;idxStr&quot;</dt> 
<dd>An arbitrary str associated with that index; this information will be passed back to &quot;FILTER&quot;.</dd> 
<dt>&quot;orderByConsumed&quot;</dt> 
<dd>A boolean telling the sqlite core if the $order_by information has been taken into account or not.</dd> 
<dt>&quot;estimatedCost&quot;</dt> 
<dd>A float that should be set to the estimated number of disk access operations required to execute this query against the virtual table. The SQLite core will often call BEST_INDEX multiple times with different constraints, obtain multiple cost estimates, then choose the query plan that gives the lowest estimate.</dd> 
<dt>&quot;estimatedRows&quot;</dt> 
<dd>An integer giving the estimated number of rows returned by that query.</dd>
</dl>
<p><i>OPEN</i></p>
<p>Called to instantiate a new cursor. The default implementation appends &quot;::Cursor&quot; to the current classname and calls NEW() within that cursor class.</p>
<p><i>_SQLITE_UPDATE</i></p>
<p>This is the dispatch method implementing the xUpdate() callback for virtual tables. The default implementation applies the algorithm described in &lt;http://sqlite.org/vtab.html#xupdate&gt; to decide to call &quot;INSERT&quot;, &quot;DELETE&quot; or &quot;UPDATE&quot;; so there is no reason to override this method in subclasses.</p>
<p><i>INSERT</i></p>

<pre>  my $rowid = $vtab-&gt;INSERT($new_rowid, @values);
</pre>
<p>This method should be overridden in subclasses to implement insertion of a new row into the virtual table. The size of the @values array corresponds to the number of columns declared through &quot;VTAB_TO_DECLARE&quot;. The $new_rowid may be explicitly given, or it may be &quot;undef&quot;, in which case the method must compute a new id and return it as the result of the method call.</p>
<p><i>DELETE</i></p>

<pre>  $vtab-&gt;INSERT($old_rowid);
</pre>
<p>This method should be overridden in subclasses to implement deletion of a row from the virtual table.</p>
<p><i>UPDATE</i></p>

<pre>  $vtab-&gt;UPDATE($old_rowid, $new_rowid, @values);
</pre>
<p>This method should be overridden in subclasses to implement a row update within the virtual table. Usually $old_rowid is equal to $new_rowid, which is a regular update; however, the rowid could be changed from a SQL statement such as</p>

<pre>  UPDATE table SET rowid=rowid+1 WHERE ...;
</pre>
<p><i>FIND_FUNCTION</i></p>

<pre>  $vtab-&gt;FIND_FUNCTION($num_args, $func_name);
</pre>
<p>When a function uses a column from a virtual table as its first argument, this method is called to see if the virtual table would like to overload the function. Parameters are the number of arguments to the function, and the name of the function. If no overloading is desired, this method should return false. To overload the function, this method should return a coderef to the function implementation.</p>
<p>Each virtual table keeps a cache of results from FIND_FUNCTION calls, so the method will be called only once for each pair &quot;($num_args, $func_name)&quot;.</p>
<p><i>BEGIN_TRANSACTION</i></p>
<p>Called to begin a transaction on the virtual table.</p>
<p><i>SYNC_TRANSACTION</i></p>
<p>Called to signal the start of a two-phase commit on the virtual table.</p>
<p><i>SYNC_TRANSACTION</i></p>
<p>Called to commit a virtual table transaction.</p>
<p><i>ROLLBACK_TRANSACTION</i></p>
<p>Called to rollback a virtual table transaction.</p>
<p><i>RENAME</i></p>

<pre>  $vtab-&gt;RENAME($new_name)
</pre>
<p>Called to rename a virtual table.</p>
<p><i>SAVEPOINT</i></p>

<pre>  $vtab-&gt;SAVEPOINT($savepoint)
</pre>
<p>Called to signal the virtual table to save its current state at savepoint $savepoint (an integer).</p>
<p><i>ROLLBACK_TO</i></p>

<pre>  $vtab-&gt;ROLLBACK_TO($savepoint)
</pre>
<p>Called to signal the virtual table to return to the state $savepoint. This will invalidate all savepoints with values greater than $savepoint.</p>
<p><i>RELEASE</i></p>

<pre>  $vtab-&gt;RELEASE($savepoint)
</pre>
<p>Called to invalidate all savepoints with values greater or equal to $savepoint.</p> <h3>Utility instance methods</h3>
<p>Methods in this section are in lower case, because they are not called directly from the sqlite kernel; these are utility methods to be called from other methods described above.</p>
<p><i>dbh</i></p>
<p>This method returns the database handle ($dbh) associated with the current virtual table.</p> <h2>CURSOR METHODS</h2> <h3>Class methods</h3>
<p><i>NEW</i></p>

<pre>  my $cursor = $cursor_class-&gt;NEW($vtable, @args)
</pre>
<p>Instantiates a new cursor. The default implementation just returns a blessed hashref with keys &quot;vtable&quot; and &quot;args&quot;.</p> <h3>Instance methods</h3>
<p><i>FILTER</i></p>

<pre>  $cursor-&gt;FILTER($idxNum, $idxStr, @values);
</pre>
<p>This method begins a search of a virtual table.</p>
<p>The $idxNum and $idxStr arguments correspond to values returned by &quot;BEST_INDEX&quot; for the chosen index. The specific meanings of those values are unimportant to SQLite, as long as &quot;BEST_INDEX&quot; and &quot;FILTER&quot; agree on what that meaning is.</p>
<p>The &quot;BEST_INDEX&quot; method may have requested the values of certain expressions using the &quot;argvIndex&quot; values of the $constraints list. Those values are passed to &quot;FILTER&quot; through the @values array.</p>
<p>If the virtual table contains one or more rows that match the search criteria, then the cursor must be left point at the first row. Subsequent calls to &quot;EOF&quot; must return false. If there are no rows match, then the cursor must be left in a state that will cause &quot;EOF&quot; to return true. The SQLite engine will use the &quot;COLUMN&quot; and &quot;ROWID&quot; methods to access that row content. The &quot;NEXT&quot; method will be used to advance to the next row.</p>
<p><i>EOF</i></p>
<p>This method must return false if the cursor currently points to a valid row of data, or true otherwise. This method is called by the SQL engine immediately after each &quot;FILTER&quot; and &quot;NEXT&quot; invocation.</p>
<p><i>NEXT</i></p>
<p>This method advances the cursor to the next row of a result set initiated by &quot;FILTER&quot;. If the cursor is already pointing at the last row when this method is called, then the cursor no longer points to valid data and a subsequent call to the &quot;EOF&quot; method must return true. If the cursor is successfully advanced to another row of content, then subsequent calls to &quot;EOF&quot; must return false.</p>
<p><i>COLUMN</i></p>

<pre>  my $value = $cursor-&gt;COLUMN($idxCol);
</pre>
<p>The SQLite core invokes this method in order to find the value for the N-th column of the current row. N is zero-based so the first column is numbered 0.</p>
<p><i>ROWID</i></p>

<pre>  my $value = $cursor-&gt;ROWID;
</pre>
<p>Returns the <i>rowid</i> of row that the cursor is currently pointing at.</p> <h2>SEE ALSO</h2>
<p>SQLite::VirtualTable is another module for virtual tables written in Perl, but designed for the reverse use case : instead of starting a Perl program, and embedding the SQLite library into it, the intended use is to start an sqlite program, and embed the Perl interpreter into it.</p> <h2>AUTHOR</h2>
<p>Laurent Dami &lt;dami@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Laurent Dami, 2014.</p>
<p>Parts of the code are borrowed from SQLite::VirtualTable, copyright (C) 2006, 2009 by Qindel Formacion y Servicios, S. L.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
