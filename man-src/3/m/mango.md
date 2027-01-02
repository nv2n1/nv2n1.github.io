---
title: "Mango(3)"
name: "mango"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango/"
description: "Mango – Pure-Perl non-blocking I/O MongoDB driver"
---

<p>Mango – Pure-Perl non-blocking I/O MongoDB driver</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango;
  use feature state;
  # Declare a Mango helper
  sub mango { state $m = Mango-&gt;new('mongodb://localhost:27017') }
  # or in a Mojolicious::Lite app
  helper mango =&gt; sub { state $m = Mango-&gt;new('mongodb://localhost:27017') };
  # Insert document
  my $oid   = mango-&gt;db('test')-&gt;collection('foo')-&gt;insert({bar =&gt; 'baz'});
  # Find document
  my $doc = mango-&gt;db('test')-&gt;collection('foo')-&gt;find_one({bar =&gt; 'baz'});
  say $doc-&gt;{bar};
  # Update document
  mango-&gt;db('test')-&gt;collection('foo')
    -&gt;update({bar =&gt; 'baz'}, {bar =&gt; 'yada'});
  # Remove document
  mango-&gt;db('test')-&gt;collection('foo')-&gt;remove({bar =&gt; 'yada'});
  # Insert document with special BSON types
  use Mango::BSON ':bson';
  my $oid = mango-&gt;db('test')-&gt;collection('foo')
    -&gt;insert({data =&gt; bson_bin("\x00\x01"), now =&gt; bson_time});
  # Non-blocking concurrent find
  my $delay = Mojo::IOLoop-&gt;delay(sub {
    my ($delay, @docs) = @_;
    ...
  });
  for my $name (qw(sri marty)) {
    my $end = $delay-&gt;begin(0);
    mango-&gt;db('test')-&gt;collection('users')-&gt;find({name =&gt; $name})-&gt;all(sub {
      my ($cursor, $err, $docs) = @_;
      $end-&gt;(@$docs);
    });
  }
  $delay-&gt;wait;
  # Event loops such as AnyEvent are supported through EV
  use EV;
  use AnyEvent;
  my $cv = AE::cv;
  mango-&gt;db('test')-&gt;command(buildInfo =&gt; sub {
    my ($db, $err, $doc) = @_;
    $cv-&gt;send($doc-&gt;{version});
  });
  say $cv-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>Mango is a pure-Perl non-blocking I/O MongoDB driver, optimized for use with the Mojolicious real-time web framework, and with multiple event loop support. Since MongoDB is still changing rapidly, only the latest stable version is supported.</p>
<p>For MongoDB 2.6 support, use Mango 1.16.</p>
<p>To learn more about MongoDB you should take a look at the official documentation &lt;http://docs.mongodb.org&gt;, the documentation included in this distribution is no replacement for it.</p>
<p>Look at Mango::Collection for CRUD operations.</p>
<p>Many arguments passed to methods as well as values of attributes get serialized to BSON with Mango::BSON, which provides many helper functions you can use to generate data types that are not available natively in Perl. All connections will be reset automatically if a new process has been forked, this allows multiple processes to share the same Mango object safely.</p>
<p>For better scalability (epoll, kqueue) and to provide IPv6, SOCKS5 as well as TLS support, the optional modules EV (4.0+), IO::Socket::IP (0.20+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (1.84+) will be used automatically if they are installed. Individual features can also be disabled with the &quot;MOJO_NO_IPV6&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p> <h2>EVENTS</h2>
<p>Mango inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>connection</h3>
<pre>  $mango-&gt;on(connection =&gt; sub {
    my ($mango, $id) = @_;
    ...
  });
</pre>
<p>Emitted when a new connection has been established.</p> <h2>ATTRIBUTES</h2>
<p>Mango implements the following attributes.</p> <h3>default_db</h3>
<pre>  my $name = $mango-&gt;default_db;
  $mango   = $mango-&gt;default_db('test');
</pre>
<p>Default database, defaults to &quot;admin&quot;.</p> <h3>hosts</h3>
<pre>  my $hosts = $mango-&gt;hosts;
  $mango    = $mango-&gt;hosts([['localhost', 3000], ['localhost', 4000]]);
</pre>
<p>Servers to connect to, defaults to &quot;localhost&quot; and port 27017.</p> <h3>inactivity_timeout</h3>
<pre>  my $timeout = $mango-&gt;inactivity_timeout;
  $mango      = $mango-&gt;inactivity_timeout(15);
</pre>
<p>Maximum amount of time in seconds a connection can be inactive before getting closed, defaults to 0. Setting the value to 0 will allow connections to be inactive indefinitely.</p> <h3>ioloop</h3>
<pre>  my $loop = $mango-&gt;ioloop;
  $mango   = $mango-&gt;ioloop(Mojo::IOLoop-&gt;new);
</pre>
<p>Event loop object to use for blocking I/O operations, defaults to a Mojo::IOLoop object.</p> <h3>j</h3>
<pre>  my $j  = $mango-&gt;j;
  $mango = $mango-&gt;j(1);
</pre>
<p>Wait for all operations to have reached the journal, defaults to 0.</p> <h3>max_bson_size</h3>
<pre>  my $max = $mango-&gt;max_bson_size;
  $mango  = $mango-&gt;max_bson_size(16777216);
</pre>
<p>Maximum size for BSON documents in bytes, defaults to 16777216 (16MB).</p> <h3>max_connections</h3>
<pre>  my $max = $mango-&gt;max_connections;
  $mango  = $mango-&gt;max_connections(5);
</pre>
<p>Maximum number of connections to use for non-blocking operations, defaults to 5.</p> <h3>max_write_batch_size</h3>
<pre>  my $max = $mango-&gt;max_write_batch_size;
  $mango  = $mango-&gt;max_write_batch_size(1000);
</pre>
<p>Maximum number of write operations to batch together, defaults to 1000.</p> <h3>protocol</h3>
<pre>  my $protocol = $mango-&gt;protocol;
  $mango       = $mango-&gt;protocol(Mango::Protocol-&gt;new);
</pre>
<p>Protocol handler, defaults to a Mango::Protocol object.</p> <h3>w</h3>
<pre>  my $w  = $mango-&gt;w;
  $mango = $mango-&gt;w(2);
</pre>
<p>Wait for all operations to have reached at least this many servers, 1 indicates just primary, 2 indicates primary and at least one secondary, defaults to 1.</p> <h3>wtimeout</h3>
<pre>  my $timeout = $mango-&gt;wtimeout;
  $mango      = $mango-&gt;wtimeout(1);
</pre>
<p>Timeout for write propagation in milliseconds, defaults to 1000.</p> <h2>METHODS</h2>
<p>Mango inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>backlog</h3>
<pre>  my $num = $mango-&gt;backlog;
</pre>
<p>Number of queued operations that have not yet been assigned to a connection.</p> <h3>db</h3>
<pre>  my $db = $mango-&gt;db;
  my $db = $mango-&gt;db('test');
</pre>
<p>Build Mango::Database object for database, uses &quot;default_db&quot; if no name is provided. Note that the reference &quot;mango&quot; in Mango::Database is weakened, so the Mango object needs to be referenced elsewhere as well.</p> <h3>from_string</h3>
<pre>  $mango
    = $mango-&gt;from_string('mongodb://sri:s3cret@localhost:3000/test?w=2');
</pre>
<p>Parse configuration from connection string.</p> <h3>get_more</h3>
<pre>  my $reply = $mango-&gt;get_more($namespace, $return, $cursor);
</pre>
<p>Perform low level &quot;GET_MORE&quot; operation. You can also append a callback to perform operation non-blocking.</p>

<pre>  $mango-&gt;get_more(($namespace, $return, $cursor) =&gt; sub {
    my ($mango, $err, $reply) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>kill_cursors</h3>
<pre>  $mango-&gt;kill_cursors(@ids);
</pre>
<p>Perform low level &quot;KILL_CURSORS&quot; operation. You can also append a callback to perform operation non-blocking.</p>

<pre>    $mango-&gt;kill_cursors(@ids =&gt; sub {
      my ($mango, $err) = @_;
      ...
    });
    Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>new</h3>
<pre>  my $mango = Mango-&gt;new;
  my $mango = Mango-&gt;new('mongodb://sri:s3cret@localhost:3000/test?w=2');
  # Using TLS encryption
  my $mango = Mango-&gt;new('mongodb://127.0.0.1:27017', tls =&gt; 1,
    tls_cert =&gt; '/path/to/certificate.pem');
</pre>
<p>Construct a new Mango object and parse connection string with &quot;from_string&quot; if necessary.</p>
<p>Not that is is <b>strongly</b> recommended to build your Mango object inside a helper function like shown in the synopsis. This is because the Mango's object reference inside Mango::Database objects is weakened to avoid memory leaks. This means your Mango instance is quickly going to get undefined after you use the &quot;db&quot; method. So, use a helper to prevent that.</p>
<p>If a username and password are provided, Mango will try to authenticate using SCRAM-SHA1. <b>Warning:</b> this will require Authen::SCRAM which is not installed by default.</p>
<p>Any extra arguments given after the connection string will be passed to the &quot;connect&quot; method from Mojo::IOLoop::Client. To connect to a server using TLS, use the options &quot;tls&quot; (boolean), &quot;tls_cert&quot; and optionally &quot;tls_ca&quot;.</p> <h3>query</h3>
<pre>  my $reply
    = $mango-&gt;query($namespace, $flags, $skip, $return, $query, $fields);
</pre>
<p>Perform low level &quot;QUERY&quot; operation. You can also append a callback to perform operation non-blocking.</p>

<pre>  $mango-&gt;query(($namespace, $flags, $skip, $return, $query, $fields) =&gt; sub {
    my ($mango, $err, $reply) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h2>DEBUGGING</h2>
<p>You can set the &quot;MANGO_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MANGO_DEBUG=1
</pre> <h2>SPONSORS</h2>
<p>Some of the work on this distribution has been sponsored by Drip Depot &lt;http://www.dripdepot.com&gt;, thank you!</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;.</p>
<p>Current maintainer: Olivier Duclos &quot;odc@cpan.org&quot;.</p> <h2>CREDITS</h2>
<p>In alphabetical order:</p>

<p>alexbyk</p><p>Andrey Khozov</p>
<p>Colin Cyr</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013-2014, Sebastian Riedel.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/oliwer/mango&gt;, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
