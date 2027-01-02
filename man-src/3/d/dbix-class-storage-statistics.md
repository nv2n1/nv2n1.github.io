---
title: "DBIx::Class::Storage::Statistics(3)"
name: "dbix-class-storage-statistics"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-statistics/"
description: "DBIx::Class::Storage::Statistics – SQL Statistics"
---

<p>DBIx::Class::Storage::Statistics – SQL Statistics</p>  <h2>DESCRIPTION</h2>
<p>This class is called by DBIx::Class::Storage::DBI as a means of collecting statistics on its actions. Using this class alone merely prints the SQL executed, the fact that it completes and begin/end notification for transactions.</p>
<p>To really use this class you should subclass it and create your own method for collecting the statistics as discussed in DBIx::Class::Manual::Cookbook.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new DBIx::Class::Storage::Statistics object.</p> <h3>debugfh</h3>
<p>Sets or retrieves the filehandle used for trace/debug output. This should be an IO::Handle compatible object (only the print method is used). By default it is initially set to STDERR - although see discussion of the DBIC_TRACE environment variable.</p>
<p>Invoked as a getter it will lazily open a filehandle and set it to autoflush (if one is not already set).</p> <h3>print</h3>
<p>Prints the specified string to our debugging filehandle. Provided to save our methods the worry of how to display the message.</p> <h3>silence</h3>
<p>Turn off all output if set to true.</p> <h3>txn_begin</h3>
<p>Called when a transaction begins.</p> <h3>txn_rollback</h3>
<p>Called when a transaction is rolled back.</p> <h3>txn_commit</h3>
<p>Called when a transaction is committed.</p> <h3>svp_begin</h3>
<p>Called when a savepoint is created.</p> <h3>svp_release</h3>
<p>Called when a savepoint is released.</p> <h3>svp_rollback</h3>
<p>Called when rolling back to a savepoint.</p> <h3>query_start</h3>
<p>Called before a query is executed. The first argument is the SQL string being executed and subsequent arguments are the parameters used for the query.</p> <h3>query_end</h3>
<p>Called when a query finishes executing. Has the same arguments as query_start.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
