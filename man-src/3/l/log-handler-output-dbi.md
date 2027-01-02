---
title: "Log::Handler::Output::DBI(3)"
name: "log-handler-output-dbi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-dbi/"
description: "Log::Handler::Output::DBI – Log messages to a database."
---

<p>Log::Handler::Output::DBI – Log messages to a database.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::DBI;
    my $db = Log::Handler::Output::DBI-&gt;new(
        # database source
        database    =&gt; "database",
        driver      =&gt; "mysql",
        host        =&gt; "127.0.0.1",
        port        =&gt; 3306,
        # or with "dbname" instead of "database"
        dbname      =&gt; "database",
        driver      =&gt; "Pg",
        host        =&gt; "127.0.0.1",
        port        =&gt; 5432,
        # or with data_source
        data_source =&gt; "dbi:mysql:database=database;host=127.0.0.1;port=3306",
        # Username and password
        user        =&gt; "user",
        password    =&gt; "password",
        # debugging
        debug       =&gt; 1,
        # table, columns and values (as string)
        table       =&gt; "messages",
        columns     =&gt; "level ctime cdate pid hostname progname message",
        values      =&gt; "%level %time %date %pid %hostname %progname %message",
        # table, columns and values (as array reference)
        table       =&gt; "messages",
        columns     =&gt; [ qw/level ctime cdate pid hostname progname message/ ],
        values      =&gt; [ qw/%level %time %date %pid %hostname %progname %message/ ],
        # table, columns and values (your own statement)
        statement   =&gt; "insert into messages (level,ctime,cdate,pid,hostname,progname,message) values (?,?,?,?,?,?,?)",
        values      =&gt; [ qw/%level %time %date %pid %hostname %progname %message/ ],
        # if you like persistent connections and want to re-connect
        persistent  =&gt; 1,
    );
    my %message = (
        level       =&gt; "ERROR",
        time        =&gt; "10:12:13",
        date        =&gt; "1999-12-12",
        pid         =&gt; $$,
        hostname    =&gt; "localhost",
        progname    =&gt; $0,
        message     =&gt; "an error here"
    );
    $db-&gt;log(\%message);</code></pre><h2>DESCRIPTION</h2>
<p>With this output you can insert messages into a database table.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::DBI object.</p>
<p>The following options are possible:</p>
<dl> 
<dt><b>data_source</b></dt> 
<dd>Set the dsn (data source name). <p>You can use this parameter instead of &quot;database&quot;, &quot;driver&quot;, &quot;host&quot; and &quot;port&quot;.</p> </dd> 
<dt><b>database</b> or <b>dbname</b></dt> 
<dd>Pass the database name.</dd> 
<dt><b>driver</b></dt> 
<dd>Pass the database driver.</dd> 
<dt><b>host</b></dt> 
<dd>Pass the hostname where the database is running.</dd> 
<dt><b>port</b></dt> 
<dd>Pass the port where the database is listened.</dd> 
<dt><b>user</b></dt> 
<dd>Pass the database user for the connect.</dd> 
<dt><b>password</b></dt> 
<dd>Pass the users password.</dd> 
<dt><b>table</b> and <b>columns</b></dt> 
<dd>With this options you can pass the table name for the insert and the columns. You can pass the columns as string or as array. Example:  <pre>    # the table name
    table =&gt; &quot;messages&quot;,
    # columns as string
    columns =&gt; &quot;level, ctime, cdate, pid, hostname, progname, message&quot;,
    # columns as array
    columns =&gt; [ qw/level ctime cdate pid hostname progname message/ ],
    </pre> <p>The statement would created as follows</p>  <pre>    insert into message (level, ctime, cdate, pid, hostname, progname, mtime, message)
                 values (?,?,?,?,?,?,?)
    </pre> </dd> 
<dt><b>statement</b></dt> 
<dd>With this option you can pass your own statement if you don't want to you the options &quot;table&quot; and &quot;columns&quot;.  <pre>    statement =&gt; &quot;insert into message (level, ctime, cdate, pid, hostname, progname, mtime, message)&quot;
                 .&quot; values (?,?,?,?,?,?,?)&quot;
    </pre> </dd> 
<dt><b>values</b></dt> 
<dd>With this option you have to set the values for the insert.  <pre>        values =&gt; &quot;%level, %time, %date, %pid, %hostname, %progname, %message&quot;,
        # or
        values =&gt; [ qw/%level %time %date %pid %hostname %progname %message/ ],
    </pre> <p>The placeholders are identical with the pattern names that you have to pass with the option &quot;message_pattern&quot; from Log::Handler.</p>  <pre>    %L   level
    %T   time
    %D   date
    %P   pid
    %H   hostname
    %N   newline
    %C   caller
    %p   package
    %f   filename
    %l   line
    %s   subroutine
    %S   progname
    %r   runtime
    %t   mtime
    %m   message
    </pre> <p>Take a look to the documentation of Log::Handler for all possible patterns.</p> </dd> 
<dt><b>persistent</b></dt> 
<dd>With this option you can enable or disable a persistent database connection and re-connect if the connection was lost. <p>This option is set to 1 on default.</p> </dd> 
<dt><b>dbi_params</b></dt> 
<dd>This option is useful if you want to pass arguments to DBI. The default is set to  <pre>    {
        PrintError =&gt; 0,
        AutoCommit =&gt; 1
    }
    </pre> <p>&quot;PrintError&quot; is deactivated because this would print error messages as warnings to STDERR.</p> <p>You can pass your own arguments - and overwrite it - with</p>  <pre>    dbi_params =&gt; { PrintError =&gt; 1, AutoCommit =&gt; 0 }
    </pre> </dd> 
<dt><b>debug</b></dt> 
<dd>With this option it's possible to enable debugging. The information can be intercepted with $SIG{__WARN__}.</dd>
</dl> <h3><b>log()</b></h3>
<p>Log a message to the database.</p>

<pre>    my $db = Log::Handler::Output::DBI-&gt;new(
        database   =&gt; &quot;database&quot;,
        driver     =&gt; &quot;mysql&quot;,
        user       =&gt; &quot;user&quot;,
        password   =&gt; &quot;password&quot;,
        host       =&gt; &quot;127.0.0.1&quot;,
        port       =&gt; 3306,
        table      =&gt; &quot;messages&quot;,
        columns    =&gt; [ qw/level ctime message/ ],
        values     =&gt; [ qw/%level %time %message/ ],
        persistent =&gt; 1,
    );
    $db-&gt;log(
        message =&gt; &quot;your message&quot;,
        level   =&gt; &quot;INFO&quot;,
        time    =&gt; &quot;2008-10-10 10:12:23&quot;,
    );
</pre>
<p>Or you can connect to the database yourself. You should notice that if the database connection lost then the logger can't re-connect to the database and would return an error. Use &quot;dbi_handle&quot; at your own risk.</p>

<pre>    my $dbh = DBI-&gt;connect(...);
    my $db = Log::Handler::Output::DBI-&gt;new(
        dbi_handle =&gt; $dbh,
        table      =&gt; &quot;messages&quot;,
        columns    =&gt; [ qw/level ctime message/ ],
        values     =&gt; [ qw/%level %time %message/ ],
    );
</pre> <h3><b>connect()</b></h3>
<p>Connect to the database.</p> <h3><b>disconnect()</b></h3>
<p>Disconnect from the database.</p> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>This function returns the last error message.</p> <h2>PREREQUISITES</h2>
<pre>    Carp
    Params::Validate
    DBI
    your DBI driver you want to use
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
