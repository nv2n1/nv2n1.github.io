---
title: "AnyEvent::DBI(3)"
name: "anyevent-dbi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-dbi/"
description: "AnyEvent::DBI – asynchronous DBI access"
---

<p>AnyEvent::DBI – asynchronous DBI access</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::DBI;
   my $cv = AnyEvent-&gt;condvar;
   my $dbh = new AnyEvent::DBI "DBI:SQLite:dbname=test.db", "", "";
   $dbh-&gt;exec ("select * from test where num=?", 10, sub {
      my ($dbh, $rows, $rv) = @_;
      $#_ or die "failure: $@";
      print "@$_\n"
         for @$rows;
      $cv-&gt;broadcast;
   });
   # asynchronously do sth. else here
   $cv-&gt;wait;</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module implements asynchronous DBI access by forking or executing separate &quot;DBI-Server&quot; processes and sending them requests.</p>
<p>It means that you can run DBI requests in parallel to other tasks.</p>
<p>With DBD::mysql, the overhead for very simple statements (&quot;select 0&quot;) is somewhere around 50% compared to an explicit prepare_cached/execute/fetchrow_arrayref/finish combination. With DBD::SQlite3, it's more like a factor of 8 for this trivial statement.</p> <h3>ERROR HANDLING</h3>
<p>This module defines a number of functions that accept a callback argument. All callbacks used by this module get their AnyEvent::DBI handle object passed as first argument.</p>
<p>If the request was successful, then there will be more arguments, otherwise there will only be the $dbh argument and $@ contains an error message.</p>
<p>A convenient way to check whether an error occurred is to check $#_ - if that is true, then the function was successful, otherwise there was an error.</p> <h3>METHODS</h3>
<dl> 
<dt>$dbh = new AnyEvent::DBI $database, $user, $pass, [key =&gt; value]...</dt> 
<dd>Returns a database handle for the given database. Each database handle has an associated server process that executes statements in order. If you want to run more than one statement in parallel, you need to create additional database handles. <p>The advantage of this approach is that transactions work as state is preserved.</p> <p>Example:</p>  <pre>   $dbh = new AnyEvent::DBI
             &quot;DBI:mysql:test;mysql_read_default_file=/root/.my.cnf&quot;, &quot;&quot;, &quot;&quot;;
    </pre> <p>Additional key-value pairs can be used to adjust behaviour:</p> </dd>
</dl> <dl> 
<dt>on_error =&gt; $callback-&gt;($dbh, $filename, $line, $fatal)</dt> 
<dd>When an error occurs, then this callback will be invoked. On entry, $@ is set to the error message. $filename and $line is where the original request was submitted. <p>If the fatal argument is true then the database connection is shut down and your database handle became invalid. In addition to invoking the &quot;on_error&quot; callback, all of your queued request callbacks are called without only the $dbh argument.</p> <p>If omitted, then &quot;die&quot; will be called on any errors, fatal or not.</p> </dd> 
<dt>on_connect =&gt; $callback-&gt;($dbh[, $success])</dt> 
<dd>If you supply an &quot;on_connect&quot; callback, then this callback will be invoked after the database connect attempt. If the connection succeeds, $success is true, otherwise it is missing and $@ contains the $DBI::errstr. <p>Regardless of whether &quot;on_connect&quot; is supplied, connect errors will result in &quot;on_error&quot; being called. However, if no &quot;on_connect&quot; callback is supplied, then connection errors are considered fatal. The client will &quot;die&quot; and the &quot;on_error&quot; callback will be called with $fatal true.</p> <p>When on_connect is supplied, connect error are not fatal and AnyEvent::DBI will not &quot;die&quot;. You still cannot, however, use the $dbh object you received from &quot;new&quot; to make requests.</p> </dd> 
<dt>fork_template =&gt; $AnyEvent::Fork-object</dt> 
<dd>&quot;AnyEvent::DBI&quot; uses &quot;AnyEvent::Fork-&gt;new&quot; to create the database slave, which in turn either &quot;exec&quot;'s a new process (similar to the old &quot;exec_server&quot; constructor argument) or uses a process forked early (see AnyEvent::Fork::Early). <p>With this argument you can provide your own fork template. This can be useful if you create a lot of &quot;AnyEvent::DBI&quot; handles and want to save memory (And speed up startup) by not having to load &quot;AnyEvent::DBI&quot; again and again into your child processes:</p>  <pre>   my $template = AnyEvent::Fork
      -&gt;new                               # create new template
      -&gt;require (&quot;AnyEvent::DBI::Slave&quot;); # preload AnyEvent::DBI::Slave module
   for (...) {
      $dbh = new AnyEvent::DBI ...
         fork_template =&gt; $template;
    </pre> </dd> 
<dt>timeout =&gt; seconds</dt> 
<dd>If you supply a timeout parameter (fractional values are supported), then a timer is started any time the DBI handle expects a response from the server. This includes connection setup as well as requests made to the backend. The timeout spans the duration from the moment the first data is written (or queued to be written) until all expected responses are returned, but is postponed for &quot;timeout&quot; seconds each time more data is returned from the server. If the timer ever goes off then a fatal error is generated. If you have an &quot;on_error&quot; handler installed, then it will be called, otherwise your program will <b>die()</b>. <p>When altering your databases with timeouts it is wise to use transactions. If you quit due to timeout while performing insert, update or schema-altering commands you can end up not knowing if the action was submitted to the database, complicating recovery.</p> <p>Timeout errors are always fatal.</p> </dd>
</dl> <p>Any additional key-value pairs will be rolled into a hash reference and passed as the final argument to the &quot;DBI-&gt;connect (...)&quot; call. For example, to suppress errors on STDERR and send them instead to an AnyEvent::Handle you could do:</p>

<pre>   $dbh = new AnyEvent::DBI
              &quot;DBI:mysql:test;mysql_read_default_file=/root/.my.cnf&quot;, &quot;&quot;, &quot;&quot;,
              PrintError =&gt; 0,
              on_error   =&gt; sub {
                 $log_handle-&gt;push_write (&quot;DBI Error: $@ at $_[1]:$_[2]\n&quot;);
              };
</pre> <dl> 
<dt>$dbh-&gt;on_error ($cb-&gt;($dbh, $filename, $line, $fatal))</dt> 
<dd>Sets (or clears, with &quot;undef&quot;) the &quot;on_error&quot; handler.</dd> 
<dt>$dbh-&gt;timeout ($seconds)</dt> 
<dd>Sets (or clears, with &quot;undef&quot;) the database timeout. Useful to extend the timeout when you are about to make a really long query.</dd> 
<dt>$dbh-&gt;attr ($attr_name[, $attr_value], $cb-&gt;($dbh, $new_value))</dt> 
<dd>An accessor for the database handle attributes, such as &quot;AutoCommit&quot;, &quot;RaiseError&quot;, &quot;PrintError&quot; and so on. If you provide an $attr_value (which might be &quot;undef&quot;), then the given attribute will be set to that value. <p>The callback will be passed the database handle and the attribute's value if successful.</p> <p>If an error occurs and the &quot;on_error&quot; callback returns, then only $dbh will be passed and $@ contains the error message.</p> </dd> 
<dt>$dbh-&gt;exec (&quot;statement&quot;, @args, $cb-&gt;($dbh, \@rows, $rv))</dt> 
<dd>Executes the given SQL statement with placeholders replaced by @args. The statement will be prepared and cached on the server side, so using placeholders is extremely important. <p>The callback will be called with a weakened AnyEvent::DBI object as the first argument and the result of &quot;fetchall_arrayref&quot; as (or &quot;undef&quot; if the statement wasn't a select statement) as the second argument.</p> <p>Third argument is the return value from the &quot;DBI-&gt;execute&quot; method call.</p> <p>If an error occurs and the &quot;on_error&quot; callback returns, then only $dbh will be passed and $@ contains the error message.</p> </dd> 
<dt>$dbh-&gt;stattr ($attr_name, $cb-&gt;($dbh, $value))</dt> 
<dd>An accessor for the statement attributes of the most recently executed statement, such as &quot;NAME&quot; or &quot;TYPE&quot;. <p>The callback will be passed the database handle and the attribute's value if successful.</p> <p>If an error occurs and the &quot;on_error&quot; callback returns, then only $dbh will be passed and $@ contains the error message.</p> </dd> 
<dt>$dbh-&gt;begin_work ($cb-&gt;($dbh[, $rc]))</dt> 
 
<dt>$dbh-&gt;commit ($cb-&gt;($dbh[, $rc]))</dt> 
 
<dt>$dbh-&gt;rollback ($cb-&gt;($dbh[, $rc]))</dt> 
<dd>The begin_work, commit, and rollback methods expose the equivalent transaction control method of the DBI driver. On success, $rc is true. <p>If an error occurs and the &quot;on_error&quot; callback returns, then only $dbh will be passed and $@ contains the error message.</p> </dd> 
<dt>$dbh-&gt;func ('string_which_yields_args_when_evaled', $func_name, $cb-&gt;($dbh, $rc, $dbi_err, $dbi_errstr))</dt> 
<dd>This gives access to database driver private methods. Because they are not standard you cannot always depend on the value of $rc or $dbi_err. Check the documentation for your specific driver/function combination to see what it returns. <p>Note that the first argument will be eval'ed to produce the argument list to the <b>func()</b> method. This must be done because the serialization protocol between the AnyEvent::DBI server process and your program does not support the passage of closures.</p> <p>Here's an example to extend the query language in SQLite so it supports an <b>intstr()</b> function:</p>  <pre>    $cv = AnyEvent-&gt;condvar;
    $dbh-&gt;func (
       q{
          instr =&gt; 2, sub {
             my ($string, $search) = @_;
             return index $string, $search;
          },
       },
       create_function =&gt; sub {
          return $cv-&gt;send ($@)
             unless $#_;
          $cv-&gt;send (undef, @_[1,2,3]);
       }
    );
    my ($err,$rc,$errcode,$errstr) = $cv-&gt;recv;
    die $err if defined $err;
    die &quot;EVAL failed: $errstr&quot;
       if $errcode;
    # otherwise, we can ignore $rc and $errcode for this particular func
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>AnyEvent, DBI, Coro::Mysql.</p> <h2>AUTHOR AND CONTACT</h2>
<pre>   Marc Lehmann &lt;schmorp@schmorp.de&gt; (current maintainer)
   http://home.schmorp.de/
   Adam Rosenstein &lt;adam@redcondor.com&gt;
   http://www.redcondor.com/
</pre>
