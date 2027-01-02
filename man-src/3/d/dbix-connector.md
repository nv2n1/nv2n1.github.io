---
title: "DBIx::Connector(3)"
name: "dbix-connector"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-connector/"
description: "DBIx::Connector – Fast, safe DBI connection and transaction management"
---

<p>DBIx::Connector – Fast, safe DBI connection and transaction management</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::Connector;
  # Create a connection.
  my $conn = DBIx::Connector-&gt;new($dsn, $username, $password, {
      RaiseError =&gt; 1,
      AutoCommit =&gt; 1,
  });
  # Get the database handle and do something with it.
  my $dbh  = $conn-&gt;dbh;
  $dbh-&gt;do('INSERT INTO foo (name) VALUES (?)', undef, 'Fred' );
  # Do something with the handle more efficiently.
  $conn-&gt;run(fixup =&gt; sub {
      $_-&gt;do('INSERT INTO foo (name) VALUES (?)', undef, 'Fred' );
  });</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Connector provides a simple interface for fast and safe DBI connection and transaction management. Connecting to a database can be expensive; you don't want your application to re-connect every time you need to run a query. The efficient thing to do is to hang on to a database handle to maintain a connection to the database in order to minimize that overhead. DBIx::Connector lets you do that without having to worry about dropped or corrupted connections.</p>
<p>You might be familiar with Apache::DBI and with the DBI's connect_cached() constructor. DBIx::Connector serves a similar need, but does a much better job. How is it different? I'm glad you asked!</p>
<ul> <li>Fork Safety <p>Like Apache::DBI, but unlike connect_cached(), DBIx::Connector create a new database connection if a new process has been &quot;fork&quot;ed. This happens all the time under mod_perl, in POE applications, and elsewhere. Works best with DBI 1.614 and higher.</p> </li> <li>Thread Safety <p>Unlike Apache::DBI or connect_cached(), DBIx::Connector will create a new database connection if a new thread has been spawned. As with &quot;fork&quot;ing, spawning a new thread can break database connections.</p> </li> <li>Works Anywhere <p>Unlike Apache::DBI, DBIx::Connector runs anywhere -- inside of mod_perl or not. Why limit yourself?</p> </li> <li>Explicit Interface <p>DBIx::Connector has an explicit interface. There is none of the magical action-at-a-distance crap that Apache::DBI is guilty of, and no global caching. I've personally diagnosed a few issues with Apache::DBI's magic, and killed it off in two different projects in favor of connect_cached(), only to be tripped up by other gotchas. No more.</p> </li> <li>Optimistic Execution <p>If you use run() and txn(), the database handle will be passed without first pinging the server. For the 99% or more of the time when the database is just there, you'll save a ton of overhead without the ping.</p> </li>
</ul>
<p>DBIx::Connector's other feature is transaction management. Borrowing an interface from DBIx::Class, DBIx::Connector offers an API that efficiently handles the scoping of database transactions so that you needn't worry about managing the transaction yourself. Even better, it offers an API for savepoints if your database supports them. Within a transaction, you can scope savepoints to behave like subtransactions, so that you can save some of your work in a transaction even if part of it fails. See txn() and svp() for the goods.</p> <h2>USAGE</h2>
<p>Unlike Apache::DBI and connect_cached(), DBIx::Connector doesn't cache database handles. Rather, for a given connection, it makes sure that the connection is just there whenever you want it, to the extent possible. The upshot is that it's safe to create a connection and then keep it around for as long as you need it, like so:</p>

<pre>  my $conn = DBIx::Connector-&gt;new(@args);
</pre>
<p>You can store the connection somewhere in your app where you can easily access it, and for as long as it remains in scope, it will try its hardest to maintain a database connection. Even across &quot;fork&quot;s (especially with DBI 1.614 and higher) and new threads, and even calls to &quot;$conn-&gt;dbh-&gt;disconnect&quot;. When you don't need it anymore, let it go out of scope and the database connection will be closed.</p>
<p>The upshot is that your code is responsible for hanging onto a connection for as long as it needs it. There is no magical connection caching like in Apache::DBI and connect_cached().</p> <h3>Execution Methods</h3>
<p>The real utility of DBIx::Connector comes from the use of the execution methods, run(), txn(), or svp(). Instead of this:</p>

<pre>  $conn-&gt;dbh-&gt;do($query);
</pre>
<p>Try this:</p>

<pre>  $conn-&gt;run(sub { $_-&gt;do($query) }); # returns retval from the sub {...}
</pre>
<p>The difference is that the run() optimistically assumes that an existing database handle is connected and executes the code reference without pinging the database. The vast majority of the time, the connection will of course still be open. You therefore save the overhead of a ping query every time you use run() (or txn()).</p>
<p>Of course, if a block passed to run() dies because the DBI isn't actually connected to the database you'd need to catch that failure and try again. DBIx::Connector provides a way to overcome this issue: connection modes.</p>
<p><i>Connection Modes</i></p>
<p>When calling run(), txn(), or svp(), each executes within the context of a &quot;connection mode.&quot; The supported modes are:</p>
<ul> <li>&quot;ping&quot;</li> <li>&quot;fixup&quot;</li> <li>&quot;no_ping&quot;</li>
</ul>
<p>Use them via an optional first argument, like so:</p>

<pre>  $conn-&gt;run(ping =&gt; sub { $_-&gt;do($query) });
</pre>
<p>Or set up a default mode via the mode() accessor:</p>

<pre>  $conn-&gt;mode('fixup');
  $conn-&gt;run(sub { $_-&gt;do($query) });
</pre>
<p>The return value of the block will be returned from the method call in scalar or array context as appropriate, and the block can use &quot;wantarray&quot; to determine the context. Returning the value makes them handy for things like constructing a statement handle:</p>

<pre>  my $sth = $conn-&gt;run(fixup =&gt; sub {
      my $sth = $_-&gt;prepare('SELECT isbn, title, rating FROM books');
      $sth-&gt;execute;
      $sth;
  });
</pre>
<p>In &quot;ping&quot; mode, run() will ping the database <i>before</i> running the block. This is similar to what Apache::DBI and the DBI's connect_cached() method do to check the database connection, and is the safest way to do so. If the ping fails, DBIx::Connector will attempt to reconnect to the database before executing the block. However, &quot;ping&quot; mode does impose the overhead of the &quot;ping&quot; every time you use it.</p>
<p>In &quot;fixup&quot; mode, DBIx::Connector executes the block without pinging the database. But in the event the block throws an exception, if DBIx::Connector finds that the database handle is no longer connected, it will reconnect to the database and re-execute the block. Therefore, the code reference should have <b>no side-effects outside of the database,</b> as double-execution in the event of a stale database connection could break something:</p>

<pre>  my $count;
  $conn-&gt;run(fixup =&gt; sub { $count++ });
  say $count; # may be 1 or 2
</pre>
<p>&quot;fixup&quot; is the most efficient connection mode. If you're confident that the block will have no deleterious side-effects if run twice, this is the best option to choose. If you decide that your block is likely to have too many side-effects to execute more than once, you can simply switch to &quot;ping&quot; mode.</p>
<p>The default is &quot;no_ping&quot;, but you likely won't ever use it directly, and isn't recommended in any event.</p>
<p>Simple, huh? Better still, go for the transaction management in txn() and the savepoint management in svp(). You won't be sorry, I promise.</p>
<p><i>Rollback Exceptions</i></p>
<p>In the event of a rollback in txn() or svp(), if the rollback itself fails, a DBIx::Connector::TxnRollbackError or DBIx::Connector::SvpRollbackError exception will be thrown, as appropriate. These classes, which inherit from DBIx::Connector::RollbackError, stringify to display both the rollback error and the transaction or savepoint error that led to the rollback, something like this:</p>

<pre>    Transaction aborted: No such table &quot;foo&quot; at foo.pl line 206.
    Transaction rollback failed: Invalid transaction ID at foo.pl line 203.
</pre>
<p>For finer-grained exception handling, you can access the individual errors via accessors:</p>
<dl> 
<dt>&quot;error&quot;</dt> 
<dd>The transaction or savepoint error.</dd> 
<dt>&quot;rollback_error&quot;</dt> 
<dd>The rollback error.</dd>
</dl>
<p>For example:</p>

<pre>  use Try::Tiny;
  try {
      $conn-&gt;txn(sub {
          # ...
      });
  } catch {
      if (eval { $_-&gt;isa('DBIx::Connector::RollbackError') }) {
          say STDERR 'Transaction aborted: ', $_-&gt;error;
          say STDERR 'Rollback failed too: ', $_-&gt;rollback_error;
      } else {
          warn &quot;Caught exception: $_&quot;;
      }
  };
</pre>
<p>If a svp() rollback fails and its surrounding txn() rollback <i>also</i> fails, the thrown DBIx::Connetor::TxnRollbackError exception object will have the savepoint rollback exception, which will be an DBIx::Connetor::SvpRollbackError exception object in its &quot;error&quot; attribute:</p>

<pre>  use Try::Tiny;
  $conn-&gt;txn(sub {
      try {
          $conn-&gt;svp(sub { # ... });
      } catch {
          if (eval { $_-&gt;isa('DBIx::Connector::RollbackError') }) {
              if (eval { $_-&gt;error-&gt;isa('DBIx::Connector::SvpRollbackError') }) {
                  say STDERR 'Savepoint aborted: ', $_-&gt;error-&gt;error;
                  say STDERR 'Its rollback failed too: ', $_-&gt;error-&gt;rollback_error;
              } else {
                  say STDERR 'Transaction aborted: ', $_-&gt;error;
              }
              say STDERR 'Transaction rollback failed too: ', $_-&gt;rollback_error;
          } else {
              warn &quot;Caught exception: $_&quot;;
          }
      };
  });
</pre>
<p>But most of the time, you should be fine with the stringified form of the exception, which will look something like this:</p>

<pre>    Transaction aborted: Savepoint aborted: No such table &quot;bar&quot; at foo.pl line 190.
    Savepoint rollback failed: Invalid savepoint name at foo.pl line 161.
    Transaction rollback failed: Invalid transaction identifier at fool.pl line 184.
</pre>
<p>This allows you to see you original SQL error, as well as the errors for the savepoint rollback and transaction rollback failures.</p> <h2>INTERFACE</h2>
<p>And now for the nitty-gritty.</p> <h3>Constructor</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $conn = DBIx::Connector-&gt;new($dsn, $username, $password, {
      RaiseError =&gt; 1,
      AutoCommit =&gt; 1,
  });
</pre>
<p>Constructs and returns a DBIx::Connector object. The supported arguments are exactly the same as those supported by the DBI. Default values for those parameters vary from the DBI as follows:</p>
<dl> 
<dt>&quot;RaiseError&quot;</dt> 
<dd>Defaults to true if unspecified, and if &quot;HandleError&quot; is unspecified. Use of the &quot;RaiseError&quot; attribute, or a &quot;HandleError&quot; attribute that always throws exceptions (such as that provided by Exception::Class::DBI), is required for the exception-handling functionality of run(), txn(), and svp() to work properly. Their explicit use is therefor recommended if for proper error handling with these execution methods.</dd> 
<dt>&quot;AutoInactiveDestroy&quot;</dt> 
<dd>Added in DBI 1.613. Defaults to true if unspecified. This is important for safe disconnects across forking processes.</dd>
</dl>
<p>In addition, explicitly setting &quot;AutoCommit&quot; to true is strongly recommended if you plan to use txn() or svp(), as otherwise you won't get the transactional scoping behavior of those two methods.</p>
<p>If you would like to execute custom logic each time a new connection to the database is made you can pass a sub as the &quot;connected&quot; key to the &quot;Callbacks&quot; parameter. See &quot;Callbacks&quot; in DBI for usage and other available callbacks.</p>
<p>Other attributes may be modified by individual drivers. See the documentation for the drivers for details:</p>
<dl> 
<dt>DBIx::Connector::Driver::MSSQL</dt> 
 
<dt>DBIx::Connector::Driver::Oracle</dt> 
 
<dt>DBIx::Connector::Driver::Pg</dt> 
 
<dt>DBIx::Connector::Driver::SQLite</dt> 
 
<dt>DBIx::Connector::Driver::mysql</dt> 
 
<dt>DBIx::Connector::Driver::Firebird</dt> 

</dl> <h3>Class Method</h3>
<p><i>&quot;connect&quot;</i><i></i></p>

<pre>  my $dbh = DBIx::Connector-&gt;connect($dsn, $username, $password, \%attr);
</pre>
<p>Syntactic sugar for:</p>

<pre>  my $dbh = DBIx::Connector-&gt;new(@args)-&gt;dbh;
</pre>
<p>Though there's probably not much point in that, as you'll generally want to hold on to the DBIx::Connector object. Otherwise you'd just use the DBI, no?</p> <h3>Instance Methods</h3>
<p><i>&quot;dbh&quot;</i><i></i></p>

<pre>  my $dbh = $conn-&gt;dbh;
</pre>
<p>Returns the connection's database handle. It will use a an existing handle if there is one, if the process has not been &quot;fork&quot;ed or a new thread spawned, and if the database is pingable. Otherwise, it will instantiate, cache, and return a new handle.</p>
<p>When called from blocks passed to run(), txn(), and svp(), dbh() assumes that the pingability of the database is handled by those methods and skips the ping(). Otherwise, it performs all the same validity checks. The upshot is that it's safe to call dbh() inside those blocks without the overhead of multiple &quot;ping&quot;s. Indeed, it's preferable to do so if you're doing lots of non-database processing in those blocks.</p>
<p><i>&quot;run&quot;</i><i></i></p>

<pre>  $conn-&gt;run(ping =&gt; sub { $_-&gt;do($query) });
</pre>
<p>Simply executes the block, locally setting $_ to and passing in the database handle. Returns the value returned by the block in scalar or array context as appropriate (and the block can use &quot;wantarray&quot; to decide what to do).</p>
<p>An optional first argument sets the connection mode, overriding that set in the mode() accessor, and may be one of &quot;ping&quot;, &quot;fixup&quot;, or &quot;no_ping&quot; (the default). See &quot;Connection Modes&quot; for further explication.</p>
<p>For convenience, you can nest calls to run() (or txn() or svp()), although the connection mode will be invoked to check the connection (or not) only in the outer-most block method call.</p>

<pre>  $conn-&gt;txn(fixup =&gt; sub {
      my $dbh = shift;
      $dbh-&gt;do($_) for @queries;
      $conn-&gt;run(sub {
          $_-&gt;do($expensive_query);
          $conn-&gt;txn(sub {
              $_-&gt;do($another_expensive_query);
          });
      });
  });
</pre>
<p>All code executed inside the top-level call to txn() will be executed in a single transaction. If you'd like subtransactions, nest svp() calls.</p>
<p>It's preferable to use dbh() to fetch the database handle from within the block if your code is doing lots of non-database stuff (shame on you!):</p>

<pre>  $conn-&gt;run(ping =&gt; sub {
      parse_gigabytes_of_xml(); # Get this out of the transaction!
      $conn-&gt;dbh-&gt;do($query);
  });
</pre>
<p>This is because dbh() will better ensure that the database handle is active and &quot;fork&quot;- and thread-safe, although it will never ping() the database when called from inside a run(), txn() or svp() block.</p>
<p><i>&quot;txn&quot;</i><i></i></p>

<pre>  my $sth = $conn-&gt;txn(fixup =&gt; sub { $_-&gt;do($query) });
</pre>
<p>Starts a transaction, executes the block, locally setting $_ to and passing in the database handle, and commits the transaction. If the block throws an exception, the transaction will be rolled back and the exception re-thrown. Returns the value returned by the block in scalar or array context as appropriate (and the block can use &quot;wantarray&quot; to decide what to do).</p>
<p>An optional first argument sets the connection mode, overriding that set in the mode() accessor, and may be one of &quot;ping&quot;, &quot;fixup&quot;, or &quot;no_ping&quot; (the default). In the case of &quot;fixup&quot; mode, this means that the transaction block will be re-executed for a new connection if the database handle is no longer connected. In such a case, a second exception from the code block will cause the transaction to be rolled back and the exception re-thrown. See &quot;Connection Modes&quot; for further explication.</p>
<p>As with run(), calls to txn() can be nested, although the connection mode will be invoked to check the connection (or not) only in the outer-most block method call. It's preferable to use dbh() to fetch the database handle from within the block if your code is doing lots of non-database processing.</p>
<p><i>&quot;svp&quot;</i><i></i></p>
<p>Executes a code block within the scope of a database savepoint if your database supports them. Returns the value returned by the block in scalar or array context as appropriate (and the block can use &quot;wantarray&quot; to decide what to do).</p>
<p>You can think of savepoints as a kind of subtransaction. What this means is that you can nest your savepoints and recover from failures deeper in the nest without throwing out all changes higher up in the nest. For example:</p>

<pre>  $conn-&gt;txn(fixup =&gt; sub {
      my $dbh = shift;
      $dbh-&gt;do('INSERT INTO table1 VALUES (1)');
      eval {
          $conn-&gt;svp(sub {
              shift-&gt;do('INSERT INTO table1 VALUES (2)');
              die 'OMGWTF?';
          });
      };
      warn &quot;Savepoint failed\n&quot; if $@;
      $dbh-&gt;do('INSERT INTO table1 VALUES (3)');
  });
</pre>
<p>This transaction will insert the values 1 and 3, but not 2.</p>

<pre>  $conn-&gt;svp(fixup =&gt; sub {
      my $dbh = shift;
      $dbh-&gt;do('INSERT INTO table1 VALUES (4)');
      $conn-&gt;svp(sub {
          shift-&gt;do('INSERT INTO table1 VALUES (5)');
      });
  });
</pre>
<p>This transaction will insert both 4 and 5.</p>
<p>Superficially, svp() resembles run() and txn(), including its support for the optional connection mode argument, but in fact savepoints can only be used within the scope of a transaction. Thus svp() will start a transaction for you if it's called without a transaction in-progress. It simply redispatches to txn() with the appropriate connection mode. Thus, this call from outside of a transaction:</p>

<pre>  $conn-&gt;svp(ping =&gt; sub {
      $conn-&gt;svp( sub { ... } );
  });
</pre>
<p>Is equivalent to:</p>

<pre>  $conn-&gt;txn(ping =&gt; sub {
      $conn-&gt;svp( sub { ... } );
  })
</pre>
<p>Savepoints are supported by the following RDBMSs:</p>
<ul> <li>PostgreSQL 8.0</li> <li>SQLite 3.6.8</li> <li>MySQL 5.0.3 (InnoDB)</li> <li>Oracle</li> <li>Microsoft SQL Server</li> <li>Firebird 1.5</li>
</ul>
<p>For all other RDBMSs, svp() works just like txn(): savepoints will be ignored and the outer-most transaction will be the only transaction. This tends to degrade well for non-savepoint-supporting databases, doing the right thing in most cases.</p>
<p><i>&quot;mode&quot;</i><i></i></p>

<pre>  my $mode = $conn-&gt;mode;
  $conn-&gt;mode('fixup');
  $conn-&gt;txn(sub { ... }); # uses fixup mode.
  $conn-&gt;mode($mode);
</pre>
<p>Gets and sets the connection mode attribute, which is used by run(), txn(), and svp() if no mode is passed to them. Defaults to &quot;no_ping&quot;. Note that inside a block passed to run(), txn(), or svp(), the mode attribute will be set to the optional first parameter:</p>

<pre>  $conn-&gt;mode('ping');
  $conn-&gt;txn(fixup =&gt; sub {
      say $conn-&gt;mode; # Outputs &quot;fixup&quot;
  });
  say $conn-&gt;mode; # Outputs &quot;ping&quot;
</pre>
<p>In this way, you can reliably tell in what mode the code block is executing.</p>
<p><i>&quot;connected&quot;</i><i></i></p>

<pre>  if ( $conn-&gt;connected ) {
      $conn-&gt;dbh-&gt;do($query);
  }
</pre>
<p>Returns true if currently connected to the database and false if it's not. You probably won't need to bother with this method; DBIx::Connector uses it internally to determine whether or not to create a new connection to the database before returning a handle from dbh().</p>
<p><i>&quot;in_txn&quot;</i><i></i></p>

<pre>  if ( $conn-&gt;in_txn ) {
     say 'Transacting!';
  }
</pre>
<p>Returns true if the connection is in a transaction. For example, inside a txn() block it would return true. It will also work if you use the DBI API to manage transactions (i.e., begin_work() or &quot;AutoCommit&quot;.</p>
<p>Essentially, this is just sugar for:</p>

<pre>  $con-&gt;run( no_ping =&gt; sub { !$_-&gt;{AutoCommit} } );
</pre>
<p>But without the overhead of the code reference or connection checking.</p>
<p><i>&quot;disconnect_on_destroy&quot;</i><i></i></p>

<pre>  $conn-&gt;disconnect_on_destroy(0);
</pre>
<p>By default, DBIx::Connector calls &quot;$dbh-&gt;disconnect&quot; when it goes out of scope and is garbage-collected by the system (that is, in its DESTROY() method). Usually this is what you want, but in some cases it might not be. For example, you might have a module that uses DBIx::Connector internally, but then makes the database handle available to callers, even after the DBIx::Connector object goes out of scope. In such a case, you don't want the database handle to be disconnected when the DBIx::Connector goes out of scope. So pass a false value to &quot;disconnect_on_destroy&quot; to prevent the disconnect. An example:</p>

<pre>  sub database_handle {
       my $conn = DBIx::Connector-&gt;new(@_);
       $conn-&gt;run(sub {
           # Do stuff here.
       });
       $conn-&gt;disconnect_on_destroy(0);
       return $conn-&gt;dbh;
  }
</pre>
<p>Of course, if you don't need to do any work with the database handle before returning it to your caller, you can just use connect():</p>

<pre>  sub database_handle {
      DBIx::Connector-&gt;connect(@_);
  }
</pre>
<p><i>&quot;disconnect&quot;</i><i></i></p>

<pre>  $conn-&gt;disconnect;
</pre>
<p>Disconnects from the database. Unless disconnect_on_destroy() has been passed a false value, DBIx::Connector uses this method internally in its &quot;DESTROY&quot; method to make sure that things are kept tidy.</p>
<p><i>&quot;driver&quot;</i><i></i></p>

<pre>  $conn-&gt;driver-&gt;begin_work( $conn-&gt;dbh );
</pre>
<p>In order to support all database features in a database-neutral way, DBIx::Connector provides a number of different database drivers, subclasses of DBIx::Connector::Driver, that offer methods to handle database communications. Although the DBI provides a standard interface, for better or for worse, not all of the drivers implement them, and some have bugs. To avoid those issues, all database communications are handled by these driver objects.</p>
<p>This can be useful if you want more fine-grained control of your transactionality. For example, to create your own savepoint within a transaction, you might do something like this:</p>

<pre>  use Try::Tiny;
  my $driver = $conn-&gt;driver;
  $conn-&gt;txn(sub {
      my $dbh = shift;
      try {
          $driver-&gt;savepoint($dbh, 'mysavepoint');
          # do stuff ...
          $driver-&gt;release('mysavepoint');
      } catch {
          $driver-&gt;rollback_to($dbh, 'mysavepoint');
      };
  });
</pre>
<p>Most often you should be able to get what you need out of txn() and svp(), but sometimes you just need the finer control. In those cases, take advantage of the driver object to keep your use of the API universal across database back-ends.</p>
<p><i>&quot;driver_name&quot;</i><i></i></p>

<pre>  my $driver_name = $conn-&gt;driver_name;
</pre>
<p>Returns the name of the DBI driver (to be) used to connect to the database.</p>
<p><i>&quot;dsn&quot;</i><i></i></p>

<pre>  my $dsn = $conn-&gt;dsn;
</pre>
<p>Returns the DBI Data Source Name originally passed to new() as the first argument.</p> <h2>SEE ALSO</h2>
<ul> <li>DBIx::Connector::Driver</li> <li>DBI</li> <li>DBIx::Class</li> <li>Catalyst::Model::DBI</li>
</ul> <h2>AUTHORS</h2>
<p>This module was written by:</p>
<dl> 
<dt>•</dt> 
<dd>David E. Wheeler &lt;david@kineticode.com&gt;</dd>
</dl>
<p>It is based on documentation, ideas, kibbitzing, and code from:</p>
<ul> <li>Tim Bunce &lt;http://tim.bunce.name&gt;</li> <li>Brandon L. Black &lt;blblack@gmail.com&gt;</li> <li>Matt S. Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Rob Kinyon &lt;rkinyon@cpan.org&gt;</li> <li>Cory G Watson &lt;gphat@cpan.org&gt;</li> <li>Anders Nor Berle &lt;berle@cpan.org&gt;</li> <li>John Siracusa &lt;siracusa@gmail.com&gt;</li> <li>Alex Pavlovic &lt;alex.pavlovic@taskforce-1.com&gt;</li> <li>Many other DBIx::Class contributors</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009-2013 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
