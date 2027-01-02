---
title: "UR::Env(3)"
name: "ur-env"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-env/"
description: "UR::Env – Environment variables that control UR behavior"
---

<p>UR::Env – Environment variables that control UR behavior</p> <h2>DESCRIPTION</h2>
<p>UR uses several environment variables to change its behavior or provide additional debugging information.</p>
<dl> 
<dt>UR_STACK_DUMP_ON_DIE &lt;bool&gt;</dt> 
<dd>When true, has the effect of turning any <b>die()</b> into a Carp::confess, meaning a stack dump will be printed after the die message.</dd> 
<dt>UR_STACK_DUMP_ON_WARN &lt;bool&gt;</dt> 
<dd>When true, has the effect of turning any <b>warn()</b> into a Carp::cluck, meaning a stack dump will be printed after the warn message.</dd> 
<dt>UR_CONTEXT_ROOT &lt;string&gt;</dt> 
<dd>The name of the Root context to instantiate when the program initializes. The default is UR::Context::DefaultRoot. Other Root Contexts can be used, for example, to connect to alternate databases when running in test mode.</dd> 
<dt>UR_CONTEXT_BASE &lt;string&gt;</dt> 
<dd>This value only changes in a sub-process which goes to its parent process for object I/O instead of the root (which is the default value for the base context in an application).</dd> 
<dt>UR_CONTEXT_CACHE_SIZE_HIGHWATER &lt;integer&gt;</dt> 
<dd>Set the object count highwater mark for the object cache pruner. See also &quot;object_cache_size_highwater&quot; in UR::Context</dd> 
<dt>UR_CONTEXT_CACHE_SIZE_LOWWATER &lt;integer&gt;</dt> 
<dd>Set the object count lowwater mark for the object cache pruner. See also &quot;object_cache_size_lowwater&quot; in UR::Context</dd> 
<dt>UR_DEBUG_OBJECT_RELEASE &lt;bool&gt;</dt> 
<dd>When true, messages will be printed to STDERR whenever objects are removed from the object cache, such as when the object pruner marks them for removal, when they are garbage collected, unloaded, or deleted.</dd> 
<dt>UR_DEBUG_OBJECT_RELEASE &lt;bool&gt;</dt> 
<dd>When true, messages will be printed to STDERR whenever the object pruner finishes its work, and show how many objects of each class were marked for removal.</dd> 
<dt>UR_CONTEXT_MONITOR_QUERY &lt;integer&gt;</dt> 
<dd>When true (non-zero), messages will be printed as the Context satisfies queries, such as when <b>get()</b> is called on a class, or while processing an iterator created through SomeClass-&gt;create_iterator and iterator-&gt;<b>next()</b>. If the value is 1, then only queries about Non-UR classes are printed. If 2, then all queries' information is printed.</dd> 
<dt>UR_DBI_MONITOR_SQL &lt;bool&gt;</dt> 
<dd>If this is true, most interactions with data sources such as connecting, disconnecting and querying will print messages to STDERR. Same as &quot;UR::DBI-&gt;monitor_sql()&quot;. Note that this affects non-DBI data sources as well, such as file-based data sources, which will render file I/O information instead of SQL.</dd> 
<dt>UR_DBI_SUMMARIZE_SQL &lt;bool&gt;</dt> 
<dd>If true, a report will be printed to STDERR as the program finishes about what SQL queries have been done during the program's execution, and how many times they were executed. This is helpful during optimization.</dd> 
<dt>UR_DBI_MONITOR_EVERY_FETCH &lt;bool&gt;</dt> 
<dd>Used in conjunction with UR_DBI_MONITOR_SQL, tells the data sources to also print messages to STDERR for each row fetched from the underlying data source. Same as &quot;UR::DBI-&gt;monitor_every_fetch()&quot;.</dd> 
<dt>UR_DBI_DUMP_STACK_ON_CONNECT &lt;bool&gt;</dt> 
<dd>Print a message to STDERR only when connecting to an underlying data source. Same as &quot;UR::DBI-&gt;dump_stack_on_connect()&quot;</dd> 
<dt>UR_DBI_EXPLAIN_SQL_MATCH &lt;string&gt;</dt> 
<dd>If the query to a data source matches the given string (interpreted as a regex), then it will attempt to do an &quot;explain plan&quot; and print the results before executing the query. Same as &quot;UR::DBI-&gt;explain_sql_match()&quot;</dd> 
<dt>UR_DBI_EXPLAIN_SQL_SLOW &lt;float&gt;</dt> 
<dd>If the time between a prepare and the first fetch of a query is longer than the given number of seconds, then it will do an &quot;explain plan&quot; and print the results. Same as &quot;UR::DBI-&gt;explain_sql_slow()&quot;</dd> 
<dt>UR_DBI_EXPLAIN_SQL_CALLSTACK &lt;bool&gt;</dt> 
<dd>Used in conjunction with UR_DBI_EXPLAIN_SQL_MATCH and UR_DBI_EXPLAIN_SQL_SLOW, prints a stack trace with Carp::longmess. Same as &quot;UR::DBI-&gt;explain_sql_callstack()&quot;</dd> 
<dt>UR_DBI_MONITOR_DML &lt;bool&gt;</dt> 
<dd>Like UR_DBI_MONITOR_SQL, but only prints information during data-altering statements, like INSERT, UPDATE or DELETE. Same as &quot;UR::DBI-&gt;monitor_dml()&quot;</dd> 
<dt>UR_DBI_NO_COMMIT &lt;bool&gt;</dt> 
<dd>If true, data source commits will be ignored. Note that saving still occurs. If you are working with a RDBMS database, this means During UR::Context-&gt;<b>commit()</b>, the insert, update and delete SQL statements will be issued, but the changes will not be committed. Useful for testing. Same as &quot;UR::DBI-&gt;no_commit()&quot;</dd> 
<dt>UR_USE_DUMMY_AUTOGENERATED_IDS &lt;bool&gt;</dt> 
<dd>If true, objects created without ID params will use a special algorithm to generate IDs. Objects with these special IDs will never be saved to a data source. Useful during testing. Same as &quot;UR::DataSource-&gt;use_dummy_autogenerated_ids&quot;</dd> 
<dt>UR_USED_LIBS</dt> 
<dd>If true, prints a message to STDERR with the contents of @INC just before the program exits.</dd> 
<dt>UR_USED_MODS</dt> 
<dd>If true, prints a message to STDERR with the keys of %INC just before the program exits. This will be a list of what modules had been loaded during the life of the program. If UR_USED_MODS is greater than 1, then it will show the key/value pairs of %INC, which will show the path each module was loaded from.</dd>
</dl>
