---
title: "DBIx::Class::Storage(3)"
name: "dbix-class-storage"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage/"
description: "DBIx::Class::Storage – Generic Storage Handler"
---

<p>DBIx::Class::Storage – Generic Storage Handler</p> <h2>DESCRIPTION</h2>
<p>A base implementation of common Storage methods. For specific information about DBI-based storage, see DBIx::Class::Storage::DBI.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Arguments: $schema</p>
<p>Instantiates the Storage object.</p> <h3>set_schema</h3>
<p>Used to reset the schema class or object which owns this storage object, such as during &quot;clone&quot; in DBIx::Class::Schema.</p> <h3>connected</h3>
<p>Returns true if we have an open storage connection, false if it is not (yet) open.</p> <h3>disconnect</h3>
<p>Closes any open storage connection unconditionally.</p> <h3>ensure_connected</h3>
<p>Initiate a connection to the storage if one isn't already open.</p> <h3>throw_exception</h3>
<p>Throws an exception - croaks.</p> <h3>txn_do</h3>
<dl> 
<dt>Arguments: $coderef, @coderef_args?</dt> 
 
<dt>Return Value: The return value of $coderef</dt> 

</dl>
<p>Executes $coderef with (optional) arguments @coderef_args atomically, returning its result (if any). If an exception is caught, a rollback is issued and the exception is rethrown. If the rollback fails, (i.e. throws an exception) an exception is thrown that includes a &quot;Rollback failed&quot; message.</p>
<p>For example,</p>

<pre>  my $author_rs = $schema-&gt;resultset('Author')-&gt;find(1);
  my @titles = qw/Night Day It/;
  my $coderef = sub {
    # If any one of these fails, the entire transaction fails
    $author_rs-&gt;create_related('books', {
      title =&gt; $_
    }) foreach (@titles);
    return $author-&gt;books;
  };
  my $rs;
  try {
    $rs = $schema-&gt;txn_do($coderef);
  } catch {
    my $error = shift;
    # Transaction failed
    die &quot;something terrible has happened!&quot;
      if ($error =~ /Rollback failed/);          # Rollback failed
    deal_with_failed_transaction();
  };
</pre>
<p>In a nested transaction (calling <b>txn_do()</b> from within a <b>txn_do()</b> coderef) only the outermost transaction will issue a &quot;txn_commit&quot;, and <b>txn_do()</b> can be called in void, scalar and list context and it will behave as expected.</p>
<p>Please note that all of the code in your coderef, including non-DBIx::Class code, is part of a transaction. This transaction may fail out halfway, or it may get partially double-executed (in the case that our DB connection failed halfway through the transaction, in which case we reconnect and restart the txn). Therefore it is best that any side-effects in your coderef are idempotent (that is, can be re-executed multiple times and get the same result), and that you check up on your side-effects in the case of transaction failure.</p> <h3>txn_begin</h3>
<p>Starts a transaction.</p>
<p>See the preferred &quot;txn_do&quot; method, which allows for an entire code block to be executed transactionally.</p> <h3>txn_commit</h3>
<p>Issues a commit of the current transaction.</p>
<p>It does <i>not</i> perform an actual storage commit unless there's a DBIx::Class transaction currently in effect (i.e. you called &quot;txn_begin&quot;).</p> <h3>txn_rollback</h3>
<p>Issues a rollback of the current transaction. A nested rollback will throw a DBIx::Class::Storage::NESTED_ROLLBACK_EXCEPTION exception, which allows the rollback to propagate to the outermost transaction.</p> <h3>svp_begin</h3>
<p>Arguments: $savepoint_name?</p>
<p>Created a new savepoint using the name provided as argument. If no name is provided, a random name will be used.</p> <h3>svp_release</h3>
<p>Arguments: $savepoint_name?</p>
<p>Release the savepoint provided as argument. If none is provided, release the savepoint created most recently. This will implicitly release all savepoints created after the one explicitly released as well.</p> <h3>svp_rollback</h3>
<p>Arguments: $savepoint_name?</p>
<p>Rollback to the savepoint provided as argument. If none is provided, rollback to the savepoint created most recently. This will implicitly release all savepoints created after the savepoint we rollback to.</p> <h3>txn_scope_guard</h3>
<p>An alternative way of transaction handling based on DBIx::Class::Storage::TxnScopeGuard:</p>

<pre> my $txn_guard = $storage-&gt;txn_scope_guard;
 $result-&gt;col1(&quot;val1&quot;);
 $result-&gt;update;
 $txn_guard-&gt;commit;
</pre>
<p>If an exception occurs, or the guard object otherwise leaves the scope before &quot;$txn_guard-&gt;commit&quot; is called, the transaction will be rolled back by an explicit &quot;txn_rollback&quot; call. In essence this is akin to using a &quot;txn_begin&quot;/&quot;txn_commit&quot; pair, without having to worry about calling &quot;txn_rollback&quot; at the right places. Note that since there is no defined code closure, there will be no retries and other magic upon database disconnection. If you need such functionality see &quot;txn_do&quot;.</p> <h3>sql_maker</h3>
<p>Returns a &quot;sql_maker&quot; object - normally an object of class &quot;DBIx::Class::SQLMaker&quot;.</p> <h3>debug</h3>
<p>Causes trace information to be emitted on the &quot;debugobj&quot; object. (or &quot;STDERR&quot; if &quot;debugobj&quot; has not specifically been set).</p>
<p>This is the equivalent to setting &quot;DBIC_TRACE&quot; in your shell environment.</p> <h3>debugfh</h3>
<p>An opportunistic proxy to -&gt;debugobj-&gt;debugfh(@_)</p>
<p>If the currently set &quot;debugobj&quot; does not have a &quot;debugfh&quot; method, caling this is a no-op.</p> <h3>debugobj</h3>
<p>Sets or retrieves the object used for metric collection. Defaults to an instance of DBIx::Class::Storage::Statistics that is compatible with the original method of using a coderef as a callback. See the aforementioned Statistics class for more information.</p> <h3>debugcb</h3>
<p>Sets a callback to be executed each time a statement is run; takes a sub reference. Callback is executed as $sub-&gt;($op, $info) where $op is SELECT/INSERT/UPDATE/DELETE and $info is what would normally be printed.</p>
<p>See &quot;debugobj&quot; for a better way.</p> <h3>cursor_class</h3>
<p>The cursor class for this Storage object.</p> <h3>deploy</h3>
<p>Deploy the tables to storage (CREATE TABLE and friends in a SQL-based Storage class). This would normally be called through &quot;deploy&quot; in DBIx::Class::Schema.</p> <h3>connect_info</h3>
<p>The arguments of &quot;connect_info&quot; are always a single array reference, and are Storage-handler specific.</p>
<p>This is normally accessed via &quot;connection&quot; in DBIx::Class::Schema, which encapsulates its argument list in an arrayref before calling &quot;connect_info&quot; here.</p> <h3>select</h3>
<p>Handle a select statement.</p> <h3>insert</h3>
<p>Handle an insert statement.</p> <h3>update</h3>
<p>Handle an update statement.</p> <h3>delete</h3>
<p>Handle a delete statement.</p> <h3>select_single</h3>
<p>Performs a select, fetch and return of data - handles a single row only.</p> <h3>columns_info_for</h3>
<p>Returns metadata for the given source's columns. This is *deprecated*, and will be removed before 1.0. You should be specifying the metadata yourself if you need it.</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>DBIC_TRACE</h3>
<p>If &quot;DBIC_TRACE&quot; is set then trace information is produced (as when the &quot;debug&quot; method is set).</p>
<p>If the value is of the form &quot;1=/path/name&quot; then the trace output is written to the file &quot;/path/name&quot;.</p>
<p>This environment variable is checked when the storage object is first created (when you call connect on your schema). So, run-time changes to this environment variable will not take effect unless you also re-connect on your schema.</p> <h3>DBIC_TRACE_PROFILE</h3>
<p>If &quot;DBIC_TRACE_PROFILE&quot; is set, DBIx::Class::Storage::Debug::PrettyTrace will be used to format the output from &quot;DBIC_TRACE&quot;. The value it is set to is the &quot;profile&quot; that it will be used. If the value is a filename the file is read with Config::Any and the results are used as the configuration for tracing. See &quot;new&quot; in SQL::Abstract::Tree for what that structure should look like.</p> <h3>DBIX_CLASS_STORAGE_DBI_DEBUG</h3>
<p>Old name for DBIC_TRACE</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Storage::DBI - reference storage implementation using DBI and a subclass of SQL::Abstract::Classic ( or similar )</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
