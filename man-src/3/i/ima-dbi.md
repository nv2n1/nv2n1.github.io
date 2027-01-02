---
title: "Ima::DBI(3)"
name: "ima-dbi"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ima-dbi/"
description: "Ima::DBI – Database connection caching and organization"
---

<p>Ima::DBI – Database connection caching and organization</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use base 'Ima::DBI';
    # Class-wide methods.
    Foo-&gt;set_db($db_name, $data_source, $user, $password);
    Foo-&gt;set_db($db_name, $data_source, $user, $password, \%attr);
    my @database_names   = Foo-&gt;db_names;
    my @database_handles = Foo-&gt;db_handles;
    Foo-&gt;set_sql($sql_name, $statement, $db_name);
    Foo-&gt;set_sql($sql_name, $statement, $db_name, $cache);
    my @statement_names   = Foo-&gt;sql_names;
    # Object methods.
    $dbh = $obj-&gt;db_*;      # Where * is the name of the db connection.
    $sth = $obj-&gt;sql_*;     # Where * is the name of the sql statement.
    $sth = $obj-&gt;sql_*(@sql_pieces);
    $obj-&gt;DBIwarn($what, $doing);
    my $rc = $obj-&gt;commit;
    my $rc = $obj-&gt;commit(@db_names);
    my $rc = $obj-&gt;rollback;
    my $rc = $obj-&gt;rollback(@db_names);</code></pre><h2>DESCRIPTION</h2>
<p>Ima::DBI attempts to organize and facilitate caching and more efficient use of database connections and statement handles by storing DBI and SQL information with your class (instead of as separate objects). This allows you to pass around just one object without worrying about a trail of DBI handles behind it.</p>
<p>One of the things I always found annoying about writing large programs with DBI was making sure that I didn't have duplicate database handles open. I was also annoyed by the somewhat wasteful nature of the prepare/execute/finish route I'd tend to go through in my subroutines. The new DBI-&gt;connect_cached and DBI-&gt;prepare_cached helped a lot, but I still had to throw around global datasource, username and password information.</p>
<p>So, after a while I grew a small library of DBI helper routines and techniques. Ima::DBI is the culmination of all this, put into a nice(?), clean(?) class to be inherited from.</p> <h3>Why should I use this thing?</h3>
<p>Ima::DBI is a little odd, and it's kinda hard to explain. So lemme explain why you'd want to use this thing...</p>
<ul> <li>Consolidation of all SQL statements and database information <p>No matter what, embedding one language into another is messy. DBI alleviates this somewhat, but I've found a tendency to have that scatter the SQL around inside the Perl code. Ima::DBI allows you to easily group the SQL statements in one place where they are easier to maintain (especially if one developer is writing the SQL, another writing the Perl). Alternatively, you can place your SQL statement alongside the code which uses it. Whatever floats your boat.</p> <p>Database connection information (data source, username, password, atrributes, etc...) can also be consolidated together and tracked.</p> <p>Both the SQL and the connection info are probably going to change a lot, so having them well organized and easy to find in the code is a Big Help.</p> </li> <li>Holds off opening a database connection until necessary. <p>While Ima::DBI is informed of all your database connections and SQL statements at compile-time, it will not connect to the database until you actually prepare a statement on that connection.</p> <p>This is obviously very good for programs that sometimes never touch the database. It's also good for code that has lots of possible connections and statements, but which typically only use a few. Kinda like an autoloader.</p> </li> <li>Easy integration of the DBI handles into your class <p>Ima::DBI causes each database handle to be associated with your class, allowing you to pull handles from an instance of your object, as well as making many oft-used DBI methods available directly from your instance.</p> <p>This gives you a cleaner OO design, since you can now just throw around the object as usual and it will carry its associated DBI baggage with it.</p> </li> <li>Honors taint mode <p>It always struck me as a design deficiency that tainted SQL statements could be passed to $sth-&gt;<b>prepare()</b>. For example:</p>  <pre>    # $user is from an untrusted source and is tainted.
    $user = get_user_data_from_the_outside_world;
    $sth = $dbh-&gt;prepare('DELETE FROM Users WHERE User = $user');
    </pre> <p>Looks innocent enough... but what if $user was the string &quot;1 OR User LIKE '%'&quot;. You just blew away all your users. Hope you have backups.</p> <p>Ima::DBI turns on the DBI-&gt;connect Taint attribute so that all DBI methods (except <b>execute()</b>) will no longer accept tainted data. See &quot;Taint&quot; in DBI for details.</p> </li> <li>Taints returned data <p>Databases should be like any other system call. It's the scary Outside World, thus it should be tainted. Simple. Ima::DBI turns on DBI's Taint attribute on each connection. This feature is overridable by passing your own Taint attribute to set_db as normal for DBI. See &quot;Taint&quot; in DBI for details.</p> </li> <li>Encapsulation of some of the more repetitive bits of everyday DBI usage <p>I get lazy a lot and I forget to do things I really should, like using <b>bind_cols()</b>, or rigorous error checking. Ima::DBI does some of this stuff automatically, other times it just makes it more convenient.</p> </li> <li>Encapsulation of DBI's cache system <p>DBI's automatic handle caching system is relatively new, and some people aren't aware of its use. Ima::DBI uses it automatically, so you don't have to worry about it. (It even makes it a bit more efficient)</p> </li> <li>Sharing of database and sql information amongst inherited classes <p>Any SQL statements and connections created by a class are available to its children via normal method inheritance.</p> </li> <li>Guarantees one connection per program. <p>One program, one database connection (per database user). One program, one prepared statement handle (per statement, per database user). That's what Ima::DBI enforces. Extremely handy in persistent environments (servers, daemons, mod_perl, FastCGI, etc...)</p> </li> <li>Encourages use of bind parameters and columns <p>Bind parameters are safer and more efficient than embedding the column information straight into the SQL statement. Bind columns are more efficient than normal fetching. Ima::DBI pretty much requires the usage of the former, and eases the use of the latter.</p> </li>
</ul> <h3>Why shouldn't I use this thing.</h3>
<ul> <li>It's all about OO <p>Although it is possible to use Ima::DBI as a stand-alone module as part of a function-oriented design, its generally not to be used unless integrated into an object-oriented design.</p> </li> <li>Overkill for small programs</li> <li>Overkill for programs with only one or two SQL statements <p>Its up to you whether the trouble of setting up a class and jumping through the necessary Ima::DBI hoops is worth it for small programs. To me, it takes just as much time to set up an Ima::DBI subclass as it would to access DBI without it... but then again I wrote the module. YMMV.</p> </li> <li>Overkill for programs that only use their SQL statements once <p>Ima::DBI's caching might prove to be an unnecessary performance hog if you never use the same SQL statement twice. Not sure, I haven't looked into it.</p> </li>
</ul> <h2>USAGE</h2>
<p>The basic steps to &quot;DBIing&quot; a class are:</p>
<dl> 
<dt>1.</dt> 
<dd>Inherit from Ima::DBI</dd> 
<dt>2.</dt> 
<dd>Set up and name all your database connections via <b>set_db()</b></dd> 
<dt>3.</dt> 
<dd>Set up and name all your SQL statements via <b>set_sql()</b></dd> 
<dt>4.</dt> 
<dd>Use sql_* to retrieve your statement handles ($sth) as needed and db_* to retrieve database handles ($dbh).</dd>
</dl>
<p>Have a look at EXAMPLE below.</p> <h2>TAINTING</h2>
<p>Ima::DBI, by default, uses DBI's Taint flag on all connections.</p>
<p>This means that Ima::DBI methods do not accept tainted data, and that all data fetched from the database will be tainted. This may be different from the DBI behavior you're used to. See &quot;Taint&quot; in DBI for details.</p> <h2>Class Methods</h2> <h3>set_db</h3>
<pre>    Foo-&gt;set_db($db_name, $data_source, $user, $password);
    Foo-&gt;set_db($db_name, $data_source, $user, $password, \%attr);
</pre>
<p>This method is used in place of DBI-&gt;connect to create your database handles. It sets up a new DBI database handle associated to $db_name. All other arguments are passed through to DBI-&gt;connect_cached.</p>
<p>A new method is created for each db you setup. This new method is called &quot;db_$db_name&quot;... so, for example, Foo-&gt;set_db(&quot;foo&quot;, ...) will create a method called &quot;<b>db_foo()</b>&quot;. (Spaces in $db_name will be translated into underscores: '_')</p>
<p>%attr is combined with a set of defaults (RaiseError =&gt; 1, AutoCommit =&gt; 0, PrintError =&gt; 0, Taint =&gt; 1). This is a better default IMHO, however it does give databases without transactions (such as MySQL when used with the default MyISAM table type) a hard time. Be sure to turn AutoCommit back on if your database does not support transactions.</p>
<p>The actual database handle creation (and thus the database connection) is held off until a prepare is attempted with this handle.</p> <h3>set_sql</h3>
<pre>    Foo-&gt;set_sql($sql_name, $statement, $db_name);
    Foo-&gt;set_sql($sql_name, $statement, $db_name, $cache);
</pre>
<p>This method is used in place of DBI-&gt;prepare to create your statement handles. It sets up a new statement handle associated to $sql_name using the database connection associated with $db_name. $statement is passed through to either DBI-&gt;prepare or DBI-&gt;prepare_cached (depending on $cache) to create the statement handle.</p>
<p>If $cache is true or isn't given, then <b>prepare_cached()</b> will be used to prepare the statement handle and it will be cached. If $cache is false then a normal <b>prepare()</b> will be used and the statement handle will be recompiled on every sql_*() call. If you have a statement which changes a lot or is used very infrequently you might not want it cached.</p>
<p>A new method is created for each statement you set up. This new method is &quot;sql_$sql_name&quot;... so, as with <b>set_db()</b>, Foo-&gt;set_sql(&quot;bar&quot;, ..., &quot;foo&quot;); will create a method called &quot;<b>sql_bar()</b>&quot; which uses the database connection from &quot;<b>db_foo()</b>&quot;. Again, spaces in $sql_name will be translated into underscores ('_').</p>
<p>The actual statement handle creation is held off until sql_* is first called on this name.</p> <h3>transform_sql</h3>
<p>To make up for the limitations of bind parameters, $statement can contain <b>sprintf()</b> style formatting (ie. %s and such) to allow dynamically generated SQL statements (so to get a real percent sign, use '%%').</p>
<p>The translation of the SQL happens in <b>transform_sql()</b>, which can be overridden to do more complex transformations. See Class::DBI for an example.</p> <h3>db_names / db_handles</h3>
<pre>  my @database_names   = Foo-&gt;db_names;
  my @database_handles = Foo-&gt;db_handles;
  my @database_handles = Foo-&gt;db_handles(@db_names);
</pre>
<p>Returns a list of the database handles set up for this class using <b>set_db()</b>. This includes all inherited handles.</p>
<p><b>db_names()</b> simply returns the name of the handle, from which it is possible to access it by converting it to a method name and calling that db method...</p>

<pre>    my @db_names = Foo-&gt;db_names;
    my $db_meth = 'db_'.$db_names[0];
    my $dbh = $foo-&gt;$db_meth;
</pre>
<p>Icky, eh? Fortunately, <b>db_handles()</b> does this for you and returns a list of database handles in the same order as <b>db_names()</b>. <b>Use this</b> <b>sparingly</b> as it will connect you to the database if you weren't already connected.</p>
<p>If given @db_names, <b>db_handles()</b> will return only the handles for those connections.</p>
<p>These both work as either class or object methods.</p> <h3>sql_names</h3>
<pre>  my @statement_names   = Foo-&gt;sql_names;
</pre>
<p>Similar to <b>db_names()</b> this returns the names of all SQL statements set up for this class using <b>set_sql()</b>, inherited or otherwise.</p>
<p>There is no corresponding <b>sql_handles()</b> because we can't know what arguments to pass in.</p> <h2>Object Methods</h2> <h3>db_*</h3>
<pre>    $dbh = $obj-&gt;db_*;
</pre>
<p>This is how you directly access a database handle you set up with set_db.</p>
<p>The actual particular method name is derived from what you told set_db.</p>
<p>db_* will handle all the issues of making sure you're already connected to the database.</p> <h3>sql_*</h3>
<pre>    $sth = $obj-&gt;sql_*;
    $sth = $obj-&gt;sql_*(@sql_pieces);
</pre>
<p>sql_*() is a catch-all name for the methods you set up with <b>set_sql()</b>. For instance, if you did:</p>

<pre>    Foo-&gt;set_sql('GetAllFoo', 'Select * From Foo', 'SomeDb');
</pre>
<p>you'd run that statement with <b>sql_GetAllFoo()</b>.</p>
<p>sql_* will handle all the issues of making sure the database is already connected, and the statement handle is prepared. It returns a prepared statement handle for you to use. (You're expected to <b>execute()</b> it)</p>
<p>If sql_*() is given a list of @sql_pieces it will use them to fill in your statement, assuming you have <b>sprintf()</b> formatting tags in your statement. For example:</p>

<pre>    Foo-&gt;set_sql('GetTable', 'Select * From %s', 'Things');
    
    # Assuming we have created an object... this will prepare the
    # statement 'Select * From Bar'
    $sth = $obj-&gt;sql_Search('Bar');
</pre>
<p>Be <b>very careful</b> with what you feed this function. It cannot do any quoting or escaping for you, so it is totally up to you to take care of that. Fortunately if you have tainting on you will be spared the worst.</p>
<p>It is recommended you only use this in cases where bind parameters will not work.</p> <h3>DBIwarn</h3>
<pre>    $obj-&gt;DBIwarn($what, $doing);
</pre>
<p>Produces a useful error for exceptions with DBI.</p>
<p><b>I'm not particularly happy with this interface</b></p>
<p>Most useful like this:</p>

<pre>    eval {
        $self-&gt;sql_Something-&gt;execute($self-&gt;{ID}, @stuff);
    };
    if($@) {
        $self-&gt;DBIwarn($self-&gt;{ID}, 'Something');
                return;
    }
</pre> <h2>Modified database handle methods</h2>
<p>Ima::DBI makes some of the methods available to your object that are normally only available via the database handle. In addition, it spices up the API a bit.</p> <h3>commit</h3>
<pre>    $rc = $obj-&gt;commit;
    $rc = $obj-&gt;commit(@db_names);
</pre>
<p>Derived from $dbh-&gt;<b>commit()</b> and basically does the same thing.</p>
<p>If called with no arguments, it causes <b>commit()</b> to be called on all database handles associated with $obj. Otherwise it commits all database handles whose names are listed in @db_names.</p>
<p>Alternatively, you may like to do: $rc = $obj-&gt;db_Name-&gt;commit;</p>
<p>If all the commits succeeded it returns true, false otherwise.</p> <h3>rollback</h3>
<pre>    $rc = $obj-&gt;rollback;
    $rc = $obj-&gt;rollback(@db_names);
</pre>
<p>Derived from $dbh-&gt;rollback, this acts just like Ima::DBI-&gt;commit, except that it calls <b>rollback()</b>.</p>
<p>Alternatively, you may like to do: $rc = $obj-&gt;db_Name-&gt;rollback;</p>
<p>If all the rollbacks succeeded it returns true, false otherwise.</p> <h2>EXAMPLE</h2>
<pre>    package Foo;
    use base qw(Ima::DBI);
    # Set up database connections (but don't connect yet)
    Foo-&gt;set_db('Users', 'dbi:Oracle:Foo', 'admin', 'passwd');
    Foo-&gt;set_db('Customers', 'dbi:Oracle:Foo', 'Staff', 'passwd');
    # Set up SQL statements to be used through out the program.
    Foo-&gt;set_sql('FindUser', &lt;&lt;&quot;SQL&quot;, 'Users');
        SELECT  *
        FROM    Users
        WHERE   Name LIKE ?
    SQL
    Foo-&gt;set_sql('ChangeLanguage', &lt;&lt;&quot;SQL&quot;, 'Customers');
        UPDATE  Customers
        SET     Language = ?
        WHERE   Country = ?
    SQL
    # rest of the class as usual.
    package main;
    $obj = Foo-&gt;new;
    eval {
        # Does connect &amp; prepare
        my $sth = $obj-&gt;sql_FindUser;
        # bind_params, execute &amp; bind_columns
        $sth-&gt;execute(['Likmi%'], [\($name)]);
        while( $sth-&gt;fetch ) {
            print $name;
        }
        # Uses cached database and statement handles
        $sth = $obj-&gt;sql_FindUser;
        # bind_params &amp; execute.
        $sth-&gt;execute('%Hock');
        @names = $sth-&gt;fetchall;
        # connects, prepares
        $rows_altered = $obj-&gt;sql_ChangeLanguage-&gt;execute(qw(es_MX mx));
    };
    unless ($@) {
        # Everything went okay, commit the changes to the customers.
        $obj-&gt;commit('Customers');
    }
    else {
        $obj-&gt;rollback('Customers');
        warn &quot;DBI failure:  $@&quot;;    
    }
</pre> <h2>USE WITH MOD_PERL, FASTCGI, ETC.</h2>
<p>To help with use in forking environments, Ima::DBI database handles keep track of the PID of the process they were openend under. If they notice a change (because you forked a new process), a new handle will be opened in the new process. This prevents a common problem seen in environments like mod_perl where people would open a handle in the parent process and then run into trouble when they try to use it from a child process.</p>
<p>Because Ima::DBI handles keeping database connections persistent and prevents problems with handles openend before forking, it is not necessary to use Apache::DBI when using Ima::DBI. However, there is one feature of Apache::DBI which you will need in a mod_perl or FastCGI environment, and that's the automatic rollback it does at the end of each request. This rollback provides safety from transactions left hanging when some perl code dies -- a serious problem which could grind your database to a halt with stale locks.</p>
<p>To replace this feature on your own under mod_perl, you can add something like this in a handler at any phase of the request:</p>

<pre>   $r-&gt;push_handlers(PerlCleanupHandler =&gt; sub {
       MyImaDBI-&gt;rollback();
   });
</pre>
<p>Here &quot;MyImaDBI&quot; is your subclass of Ima::DBI. You could also make this into an actual module and set the PerlCleanupHandler from your httpd.conf. A similar approach should work in any long-running environment which has a hook for running some code at the end of each request.</p> <h2>TODO, Caveat, BUGS, etc....</h2>
<dl> 
<dt>I seriously doubt that it's thread safe.</dt> 
<dd>You can bet cupcackes to sno-cones that much havoc will be wrought if Ima::DBI is used in a threaded Perl.</dd> 
<dt>Should make use of private_* handle method to store information</dt> 
 
<dt>The docs stink.</dt> 
<dd>The docs were originally written when I didn't have a good handle on the module and how it will be used in practical cases. I need to rewrite the docs from the ground up.</dd> 
<dt>Need to add debugging hooks.</dt> 
<dd>The thing which immediately comes to mind is a Verbose flag to print out SQL statements as they are made as well as mention when database connections are made, etc...</dd>
</dl> <h2>MAINTAINERS</h2>
<p>Tony Bowden &lt;tony@tmtm.com&gt; and Perrin Harkins &lt;perrin@elem.com&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>LICENSE</h2>
<p>This module is free software. You may distribute under the same terms as Perl itself. IT COMES WITHOUT WARRANTY OF ANY KIND.</p> <h2>THANKS MUCHLY</h2>
<p>Tim Bunce, for enduring many DBI questions and adding Taint, prepare_cached and connect_cached methods to DBI, simplifying this greatly!</p>
<p>Arena Networks, for effectively paying for Mike to write most of this module.</p> <h2>SEE ALSO</h2>
<p>DBI.</p>
<p>You may also choose to check out Class::DBI which hides most of this from view.</p>
