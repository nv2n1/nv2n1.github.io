---
title: "Log::Log4perl::Appender::DBI(3)"
name: "log-log4perl-appender-dbi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-dbi/"
description: "Log::Log4perl::Appender::DBI – implements appending to a DB"
---

<p>Log::Log4perl::Appender::DBI – implements appending to a DB</p> <h2>SYNOPSIS</h2>
<pre><code>    my $config = q{
     log4j.category = WARN, DBAppndr
     log4j.appender.DBAppndr             = Log::Log4perl::Appender::DBI
     log4j.appender.DBAppndr.datasource  = DBI:CSV:f_dir=t/tmp
     log4j.appender.DBAppndr.username    = bobjones
     log4j.appender.DBAppndr.password    = 12345
     log4j.appender.DBAppndr.sql         = \
        insert into log4perltest           \
        (loglevel, custid, category, message, ipaddr) \
        values (?,?,?,?,?)
     log4j.appender.DBAppndr.params.1 = %p    
                                   #2 is custid from the log() call
     log4j.appender.DBAppndr.params.3 = %c
                                   #4 is the message from log()
                                   #5 is ipaddr from log()
     log4j.appender.DBAppndr.usePreparedStmt = 1
      #--or--
     log4j.appender.DBAppndr.bufferSize = 2
     #just pass through the array of message items in the log statement
     log4j.appender.DBAppndr.layout    = Log::Log4perl::Layout::NoopLayout
     log4j.appender.DBAppndr.warp_message = 0
     #driver attributes support
     log4j.appender.DBAppndr.attrs.f_encoding = utf8
    };
    Log::Log4perl::init ( \$config ) ;                                      
    my $logger = Log::Log4perl-&gt;get_logger () ;                             
    $logger-&gt;warn( $custid, 'big problem!!', $ip_addr );</code></pre><h2>CAVEAT</h2>
<p>This is a very young module and there are a lot of variations in setups with different databases and connection methods, so make sure you test thoroughly! Any feedback is welcome!</p> <h2>DESCRIPTION</h2>
<p>This is a specialized Log::Dispatch object customized to work with log4perl and its abilities, originally based on Log::Dispatch::DBI by Tatsuhiko Miyagawa but with heavy modifications.</p>
<p>It is an attempted compromise between what Log::Dispatch::DBI was doing and what log4j's JDBCAppender does. Note the log4j docs say the JDBCAppender &quot;is very likely to be completely replaced in the future.&quot;</p>
<p>The simplest usage is this:</p>

<pre>    log4j.category = WARN, DBAppndr
    log4j.appender.DBAppndr            = Log::Log4perl::Appender::DBI
    log4j.appender.DBAppndr.datasource = DBI:CSV:f_dir=t/tmp
    log4j.appender.DBAppndr.username   = bobjones
    log4j.appender.DBAppndr.password   = 12345
    log4j.appender.DBAppndr.sql        = \
       INSERT INTO logtbl                \
          (loglevel, message)            \
          VALUES ('%c','%m')
    log4j.appender.DBAppndr.layout    = Log::Log4perl::Layout::PatternLayout
    $logger-&gt;fatal('fatal message');
    $logger-&gt;warn('warning message');
    ===============================
    |FATAL|fatal message          |
    |WARN |warning message        |
    ===============================
</pre>
<p>But the downsides to that usage are:</p>
<ul> <li>You'd better be darn sure there are not quotes in your log message, or your insert could have unforeseen consequences! This is a very insecure way to handle database inserts, using place holders and bind values is much better, keep reading. (Note that the log4j docs warn &quot;Be careful of quotes in your messages!&quot;) <b>*</b>.</li> <li>It's not terribly high-performance, a statement is created and executed for each log call.</li> <li>The only run-time parameter you get is the %m message, in reality you probably want to log specific data in specific table columns.</li>
</ul>
<p>So let's try using placeholders, and tell the logger to create a prepared statement handle at the beginning and just reuse it (just like Log::Dispatch::DBI does)</p>

<pre>    log4j.appender.DBAppndr.sql = \
       INSERT INTO logtbl \
          (custid, loglevel, message) \
          VALUES (?,?,?)
    #---------------------------------------------------
    #now the bind values:
                                  #1 is the custid
    log4j.appender.DBAppndr.params.2 = %p    
                                  #3 is the message
    #---------------------------------------------------
    log4j.appender.DBAppndr.layout    = Log::Log4perl::Layout::NoopLayout
    log4j.appender.DBAppndr.warp_message = 0
    
    log4j.appender.DBAppndr.usePreparedStmt = 1
    
    
    $logger-&gt;warn( 1234, 'warning message' );
</pre>
<p>Now see how we're using the '?' placeholders in our statement? This means we don't have to worry about messages that look like</p>

<pre>    invalid input: 1234';drop table custid;
</pre>
<p>fubaring our database!</p>
<p>Normally a list of things in the logging statement gets concatenated into a single string, but setting &quot;warp_message&quot; to 0 and using the NoopLayout means that in</p>

<pre>    $logger-&gt;warn( 1234, 'warning message', 'bgates' );
</pre>
<p>the individual list values will still be available for the DBI appender later on. (If &quot;warp_message&quot; is not set to 0, the default behavior is to join the list elements into a single string. If PatternLayout or SimpleLayout are used, their attempt to &quot;render()&quot; your layout will result in something like &quot;ARRAY(0x841d8dc)&quot; in your logs. More information on &quot;warp_message&quot; is in Log::Log4perl::Appender.)</p>
<p>In your insert SQL you can mix up '?' placeholders with conversion specifiers (%c, %p, etc) as you see fit--the logger will match the question marks to params you've defined in the config file and populate the rest with values from your list. If there are more '?' placeholders than there are values in your message, it will use undef for the rest. For instance,</p>

<pre>        log4j.appender.DBAppndr.sql =                 \
           insert into log4perltest                   \
           (loglevel, message, datestr, subpoena_id)\
           values (?,?,?,?)
        log4j.appender.DBAppndr.params.1 = %p
        log4j.appender.DBAppndr.params.3 = %d
        log4j.appender.DBAppndr.warp_message=0
        $logger-&gt;info('arrest him!', $subpoena_id);
</pre>
<p>results in the first '?' placeholder being bound to %p, the second to &quot;arrest him!&quot;, the third to the date from &quot;%d&quot;, and the fourth to your $subpoenaid. If you forget the $subpoena_id and just log</p>

<pre>        $logger-&gt;info('arrest him!');
</pre>
<p>then you just get undef in the fourth column.</p>
<p>If the logger statement is also being handled by other non-DBI appenders, they will just join the list into a string, joined with $Log::Log4perl::JOIN_MSG_ARRAY_CHAR (default is an empty string).</p>
<p>And see the &quot;usePreparedStmt&quot;? That creates a statement handle when the logger object is created and just reuses it. That, however, may be problematic for long-running processes like webservers, in which case you can use this parameter instead</p>

<pre>    log4j.appender.DBAppndr.bufferSize=2
</pre>
<p>This copies log4j's JDBCAppender's behavior, it saves up that many log statements and writes them all out at once. If your INSERT statement uses only ? placeholders and no %x conversion specifiers it should be quite efficient because the logger can re-use the same statement handle for the inserts.</p>
<p>If the program ends while the buffer is only partly full, the DESTROY block should flush the remaining statements, if the DESTROY block runs of course.</p>
<p>* <i>As I was writing this, Danko Mannhaupt was coming out with his</i> <i>improved log4j JDBCAppender (http://www.mannhaupt.com/danko/projects/)</i> <i>which overcomes many of the drawbacks of the original JDBCAppender.</i></p> <h2>DESCRIPTION 2</h2>
<p>Or another way to say the same thing:</p>
<p>The idea is that if you're logging to a database table, you probably want specific parts of your log information in certain columns. To this end, you pass an list to the log statement, like</p>

<pre>    $logger-&gt;warn('big problem!!',$userid,$subpoena_nr,$ip_addr);
</pre>
<p>and the array members drop into the positions defined by the placeholders in your SQL statement. You can also define information in the config file like</p>

<pre>    log4j.appender.DBAppndr.params.2 = %p
</pre>
<p>in which case those numbered placeholders will be filled in with the specified values, and the rest of the placeholders will be filled in with the values from your log statement's array.</p> <h2>MISC PARAMETERS</h2>
<dl> 
<dt>usePreparedStmt</dt> 
<dd>See above.</dd> 
<dt>warp_message</dt> 
<dd>see Log::Log4perl::Appender</dd> 
<dt>max_col_size</dt> 
<dd>If you're used to just throwing debugging messages like huge stacktraces into your logger, some databases (Sybase's DBD!!) may surprise you by choking on data size limitations. Normally, the data would just be truncated to fit in the column, but Sybases's DBD it turns out maxes out at 255 characters. Use this parameter in such a situation to truncate long messages before they get to the INSERT statement.</dd>
</dl> <h2>CHANGING DBH CONNECTIONS (POOLING)</h2>
<p>If you want to get your dbh from some place in particular, like maybe a pool, subclass and override <b>_init()</b> and/or <b>create_statement()</b>, for instance</p>

<pre>    sub _init {
        ; #no-op, no pooling at this level
    }
    sub create_statement {
        my ($self, $stmt) = @_;
    
        $stmt || croak &quot;Log4perl: sql not set in &quot;.__PACKAGE__;
    
        return My::Connections-&gt;getConnection-&gt;prepare($stmt) 
            || croak &quot;Log4perl: DBI-&gt;prepare failed $DBI::errstr\n$stmt&quot;;
    }
</pre> <h2>LIFE OF CONNECTIONS</h2>
<p>If you're using &quot;log4j.appender.DBAppndr.usePreparedStmt&quot; this module creates an sth when it starts and keeps it for the life of the program. For long-running processes (e.g. mod_perl), connections might go stale, but if &quot;Log::Log4perl::Appender::DBI&quot; tries to write a message and figures out that the DB connection is no longer working (using DBI's ping method), it will reconnect.</p>
<p>The reconnection process can be controlled by two parameters, &quot;reconnect_attempts&quot; and &quot;reconnect_sleep&quot;. &quot;reconnect_attempts&quot; specifies the number of reconnections attempts the DBI appender performs until it gives up and dies. &quot;reconnect_sleep&quot; is the time between reconnection attempts, measured in seconds. &quot;reconnect_attempts&quot; defaults to 1, &quot;reconnect_sleep&quot; to 0.</p>
<p>Alternatively, use &quot;Apache::DBI&quot; or &quot;Apache::DBI::Cache&quot; and read CHANGING DB CONNECTIONS above.</p>
<p>Note that &quot;Log::Log4perl::Appender::DBI&quot; holds one connection open for every appender, which might be too many.</p> <h2>SEE ALSO</h2>
<p>Log::Dispatch::DBI</p>
<p>Log::Log4perl::JavaMap::JDBCAppender</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
