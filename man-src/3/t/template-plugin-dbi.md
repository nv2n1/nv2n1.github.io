---
title: "Template::Plugin::DBI(3)"
name: "template-plugin-dbi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-dbi/"
description: "Template::Plugin::DBI – Template interface to the DBI module"
---

<p>Template::Plugin::DBI – Template interface to the DBI module</p> <h2>SYNOPSIS</h2>
<p>Making an implicit database connection:</p><pre><code>    # ...using positional arguments
    [% USE DBI('dbi:driver:dbname', 'user', 'pass') %]
    # ...using named parameters
    [% USE DBI( database = 'dbi:driver:dbname',
                username = 'user', 
                password = 'pass' )
    %]
    # ...using short named parameters (4 lzy ppl and bad typsits)
    [% USE DBI( db   = 'driver:dbname',
                user = 'user', 
                pass = 'pass' )
    %]
    # ...or an existing DBI database handle
    [% USE DBI( dbh = my_dbh_ref ) %]</code></pre><p>Making explicit database connections:</p><pre><code>    [% USE DBI %]
    [% DBI.connect(db, user, pass) %]
       ...
    [% DBI.connect(new_db, new_user, new_pass) %]
       ...
    [% DBI.disconnect %]      # final disconnect is optional</code></pre><p>Making an automagical database connection using DBI_DSN environment variable:</p><pre><code>    [% USE DBI %]</code></pre><p>Making database queries:</p><pre><code>    # single step query
    [% FOREACH user = DBI.query('SELECT * FROM users') %]
       [% user.uid %] blah blah [% user.name %] etc. etc.
    [% END %]
    # two stage prepare/execute
    [% query = DBI.prepare('SELECT * FROM users WHERE uid = ?') %]
    [% FOREACH user = query.execute('sam') %]
       ...
    [% END %]
    [% FOREACH user = query.execute('abw') %]
       ...
    [% END %]</code></pre><p>Making non-SELECT statements:</p><pre><code>    [% IF DBI.do("DELETE FROM users WHERE uid = '$uid'") %]
       The user '[% uid %]' was successfully deleted.
    [% END %]</code></pre><p>Using named DBI connections:</p><pre><code>    [% USE one = DBI(...) %]
    [% USE two = DBI(...) %]
    [% FOREACH item = one.query("SELECT ...etc...") %]
       ...
    [% END %]
    [% FOREACH item = two.query("SELECT ...etc...") %]
       ...
    [% END %]</code></pre><p>Tieing to a database table (via Tie::DBI):</p><pre><code>    [% people = DBI.tie('users', 'uid') %]
    [% me = people.abw %]   # =&gt; SELECT * FROM users WHERE uid='abw'
    I am [% me.name %]
    # clobber option allows table updates (see Tie::DBI)
    [% people = DBI.tie('users', 'uid', clobber=1) %]
    [% people.abw.name = 'not a number' %]
    I am [% people.abw.name %]   # I am a free man!</code></pre><h2>DESCRIPTION</h2>
<p>This Template Toolkit plugin module provides an interface to the Perl DBI/DBD modules, allowing you to integrate SQL queries into your template documents. It also provides an interface via the Tie::DBI module (if installed on your system) so that you can access database records without having to embed any SQL in your templates.</p>
<p>A DBI plugin object can be created as follows:</p>

<pre>    [% USE DBI %]
</pre>
<p>This creates an uninitialised DBI object. You can then open a connection to a database using the <b>connect()</b> method.</p>

<pre>    [% DBI.connect('dbi:driver:dbname', 'user', 'pass') %]
</pre>
<p>The DBI connection can be opened when the plugin is created by passing arguments to the constructor, called from the USE directive.</p>

<pre>    [% USE DBI('dbi:driver:dbname', 'user', 'pass') %]
</pre>
<p>You can also use named parameters to provide the data source connection string, user name and password.</p>

<pre>    [% USE DBI(database =&gt; 'dbi:driver:dbname',
               username =&gt; 'user',
               password =&gt; 'pass')  %]
</pre>
<p>For backwards compatability with previous versions of this plugin, you can also spell 'database' as 'data_source'.</p>

<pre>    [% USE DBI(data_source =&gt; 'dbi:driver:dbname',
               username    =&gt; 'user',
               password    =&gt; 'pass')  %]
</pre>
<p>Lazy Template hackers may prefer to use 'db', 'dsn' or 'connect' as a shorthand form of the 'database' parameter, and 'user' and 'pass' as shorthand forms of 'username' and 'password', respectively. You can also drop the 'dbi:' prefix from the database connect string because the plugin will add it on for you automagically.</p>

<pre>    [% USE DBI(db   =&gt; 'driver:dbname',
               user =&gt; 'user',
               pass =&gt; 'pass')  %]
</pre>
<p>Any additional DBI attributes can be specified as named parameters. The 'PrintError' attribute defaults to 0 unless explicitly set true.</p>

<pre>    [% USE DBI(db, user, pass, ChopBlanks=1) %]
</pre>
<p>An alternate variable name can be provided for the plugin as per regular Template Toolkit syntax:</p>

<pre>    [% USE mydb = DBI('dbi:driver:dbname', 'user', 'pass') %]
    [% FOREACH item = mydb.query('SELECT * FROM users') %]
       ...
    [% END %]
</pre>
<p>You can also specify the DBI plugin name in lower case if you prefer:</p>

<pre>    [% USE dbi(dsn, user, pass) %]
    [% FOREACH item = dbi.query('SELECT * FROM users') %]
       ...
    [% END %]
</pre>
<p>The <b>disconnect()</b> method can be called to explicitly disconnect the current database, but this generally shouldn't be necessary as it is called automatically when the plugin goes out of scope. You can call <b>connect()</b> at any time to open a connection to another database. The previous connection will be closed automatically.</p>
<p>Internally, the DBI <b>connect_cached()</b> method is used instead of the <b>connect()</b> method. This allows for connection caching in a server environment, such as when the Template Toolkit is used from an Apache mod_perl handler. In such a case, simply enable the mod_env module and put in a line such as:</p>

<pre>    SetEnv DBI_DSN &quot;dbi:mysql:dbname;host=dbhost; 
                              user=uname;password=pword&quot;
</pre>
<p>(NOTE: the string shown here is split across 2 lines for the sake of reasonable page formatting, but you should specify it all as one long string with no spaces or newlines).</p>
<p>You can then use the DBI plugin without any parameters or the need to explicitly call <b>connect()</b>.</p>
<p>Once you've loaded a DBI plugin and opened a database connection using one of the techniques shown above, you can then make queries on the database using the familiar dotted notation:</p>

<pre>    [% FOREACH user = DBI.query('SELECT * FROM users') %]
       [% user.uid %] blah blah [% user.name %] etc. etc.
    [% END %]
</pre>
<p>The <b>query()</b> method prepares a query and executes it all in one go. If you want to repeat a query with different parameters then you can use a separate prepare/execute cycle.</p>

<pre>    [% query = DBI.prepare('SELECT * FROM users WHERE uid = ?') %]
    [% FOREACH user = query.execute('sam') %]
       ...
    [% END %]
    [% FOREACH user = query.execute('abw') %]
       ...
    [% END %]
</pre>
<p>The <b>query()</b> and <b>execute()</b> methods return an iterator object which manages the result set returned. You can save a reference to the iterator and access methods like <b>size()</b> to determine the number of rows returned by a query.</p>

<pre>    [% users = DBI.query('SELECT * FROM users') %]
    [% users.size %] records returned
</pre>
<p>or even</p>

<pre>    [% DBI.query('SELECT * FROM users').size %]
</pre>
<p>When used within a FOREACH loop, the iterator is always aliased to the special &quot;loop&quot; variable. This makes it possible to do things like this:</p>

<pre>    [% FOREACH user = DBI.query('SELECT * FROM users') %]
       [% loop.count %]/[% loop.size %]: [% user.name %]
    [% END %]
</pre>
<p>to generate a result set of the form:</p>

<pre>    1/3: Jerry Garcia
    2/3: Kurt Cobain
    3/3: Freddie Mercury
</pre>
<p>See Template::Iterator for further details on iterators and the methods that they implement.</p>
<p>The DBI plugin also provides the <b>do()</b> method to execute non-SELECT statements like this:</p>

<pre>    [% IF DBI.do(&quot;DELETE FROM users WHERE uid = '$uid'&quot;) %]
       The user '[% uid %]' was successfully deleted.
    [% END %]
</pre>
<p>The plugin also allows you to create a tie to a table in the database using the Tie::DBI module. Simply call the <b>tie()</b> method, passing the name of the table and the primary key as arguments.</p>

<pre>    [% people = DBI.tie('person', 'uid') %]
</pre>
<p>You can then access records in the database table as if they were entries in the 'people' hash.</p>

<pre>    My name is [% people.abw.name %]
</pre>
<p>IMPORTANT NOTE: the XS Stash (Template::Stash::XS) does not currently support access to tied hashes. If you are using the XS stash and having problems then you should try enabling the regular stash instead. You can do this by setting $Template::Config::STASH to 'Template::Stash' before instantiating the Template object.</p> <h2>OBJECT METHODS</h2> <h3>connect($database, $username, $password)</h3>
<p>Establishes a database connection. This method accepts both positional and named parameter syntax. e.g.</p>

<pre>    [% DBI.connect( 'dbi:driver:dbname', 'timmy', 'sk8D00Dz' ) %]
    [% DBI.connect( database = 'dbi:driver:dbname'
                    username = 'timmy' 
                    password = 'sk8D00Dz' ) %]
</pre>
<p>The connect method allows you to connect to a data source explicitly. It can also be used to reconnect an exisiting object to a different data source.</p>
<p>If you already have a database handle then you can instruct the plugin to reuse it by passing it as the 'dbh' parameter.</p>

<pre>    [% DBI.connect( dbh = my_dbh_ref ) %]
</pre> <h3>query($sql,[\%args],[@bind_values])</h3>
<p>This method submits an SQL query to the database and creates an iterator object to return the results. This may be used directly in a FOREACH directive as shown below. Data is automatically fetched a row at a time from the query result set as required for memory efficiency.</p>

<pre>    [% FOREACH user = DBI.query('SELECT * FROM users') %]
       Each [% user.field %] can be printed here
    [% END %]
</pre> <h3>prepare($sql,[\%args])</h3>
<p>Prepare a query for later execution. This returns a compiled query object (of the Template::Plugin::DBI::Query class) on which the <b>execute()</b> method can subsequently be called.</p>

<pre>    [% query = DBI.prepare('SELECT * FROM users WHERE id = ?') %]
</pre> <h3>execute(@bind_values)</h3>
<p>Execute a previously prepared query. This method should be called on the query object returned by the <b>prepare()</b> method. Returns an iterator object which can be used directly in a FOREACH directive.</p>

<pre>    [% query = DBI.prepare('SELECT * FROM users WHERE manager = ?') %]
    [% FOREACH minion = query.execute('abw') %]
       [% minion.name %]
    [% END %]
    [% FOREACH minion = query.execute('sam') %]
       [% minion.name %]
    [% END %]
</pre> <h3>do($sql,[\%attr,[@bind_values]])</h3>
<p>The <b>do()</b> method executes a sql statement from which no records are returned. It will return true if the statement was successful</p>

<pre>    [% IF DBI.do(&quot;DELETE FROM users WHERE uid = 'sam'&quot;) %]
       The user was successfully deleted.
    [% END %]
</pre> <h3>tie($table, $key, \%args)</h3>
<p>Returns a reference to a hash array tied to a table in the database, implemented using the Tie::DBI module. You should pass the name of the table and the key field as arguments.</p>

<pre>    [% people = DBI.tie('users', 'uid') %]
</pre>
<p>Or if you prefer, you can use the 'table' and 'key' named parameters.</p>

<pre>    [% people = DBI.tie(table='users', key='uid') %]
</pre>
<p>In this example, the Tie::DBI module will convert the accesses into the 'people' hash into SQL queries of the form:</p>

<pre>    SELECT * FROM users WHERE uid=?
</pre>
<p>For example:</p>

<pre>    [% me = people.abw %]
</pre>
<p>The record returned can then be accessed just like a normal hash.</p>

<pre>    I am [% me.name %]
</pre>
<p>You can also do things like this to iterate through all the records in a table.</p>

<pre>    [% FOREACH uid = people.keys.sort;
            person = people.$uid 
    %] 
        * [% person.id %] : [% person.name %]
    [% END %]
</pre>
<p>With the 'clobber' (or 'CLOBBER') option set you can update the record and have those changes automatically permeated back into the database.</p>

<pre>    [% people = DBI.tie('users', 'uid', clobber=1) %]
    [% people.abw.name = 'not a number' %]
    I am [% people.abw.name %]  # I am a free man!
</pre>
<p>And you can also add new records.</p>

<pre>    [% people.newguy = {
           name = 'Nobby Newguy'
           ...other fields...
       }
    %]
</pre>
<p>See Tie::DBI for further information on the 'CLOBBER' option.</p> <h3>quote($value, $type)</h3>
<p>Calls the <b>quote()</b> method on the underlying DBI handle to quote the value specified in the appropriate manner for its type.</p> <h3>dbh</h3>
<pre>  [% DBI.dbh() %]
</pre>
<p>Return the database handle currently in use by the plugin.</p> <h3>disconnect</h3>
<pre>  [% DBI.disconnect() %]
</pre>
<p>Disconnects the current database.</p> <h3>fetch</h3>
<pre>  [% DBI.fetch('Name') %]
</pre>
<p>Fetches an attribute from the connected database handle. Throws an exception when not connected.</p> <h3>store</h3>
<pre>  [% DBI.store('RowCacheSize',0) %]
</pre>
<p>Stores an attribute in the connected database handle. Throws an exception when not connected.</p> <h2>ITERATOR METHODS</h2> <h3>get_all</h3>
<pre>  [% allhash = result.get_all() %]
</pre>
<p>Returns all (remaining) rows as a hash.</p> <h3>get_all_list</h3>
<pre>  [% allhash = result.get_all_list() %]
</pre>
<p>Returns all (remaining) rows as a list.</p> <h3>rows</h3>
<p>Returns the number of affected rows of the executed statement.</p> <h3>get_colnames</h3>
<p>Returns the lowercase column names ($sth attribute &quot;-&gt;{NAME_lc}&quot;).</p> <h3>get_COLnames</h3>
<p>Returns the uppercase column names ($sth attribute &quot;-&gt;{NAME_uc}&quot;).</p> <h3>fetch</h3>
<p>Fetches an attribute from the statement handle.</p>

<pre>  [% result.fetch('FetchHashKeyName') %]
</pre> <h3>store</h3>
<p>Stores an attribute to the statement handle.</p>

<pre>  [% result.store('FetchHashKeyName','NAME_lc') %]
</pre> <h2>AUTHORS</h2>
<p>The DBI plugin was originally written by Simon A Matthews, and distributed as a separate module. It was integrated into the Template Toolkit distribution for version 2.00 and includes contributions from Andy Wardley, Craig Barratt, Dave Hodgkinson and Rafael Kitover. Andy Wardley extracted it back into a separate distribution in May 2006. After that, in 2010 Jens Rehsack maintains this distribution.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 1999-2006 Simon Matthews, Andy Wardley.  All Rights Reserved.
  Copyright (C) 2010 Jens Rehsack.  All Rights Reserved
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template Template::Plugins, DBI, Tie::DBI</p>
