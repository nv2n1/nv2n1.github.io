---
title: "AnyEvent::RipeRedis(3)"
name: "anyevent-riperedis"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-riperedis/"
description: "AnyEvent::RipeRedis – Flexible non-blocking Redis client"
---

<p>AnyEvent::RipeRedis – Flexible non-blocking Redis client</p> <h2>SYNOPSIS</h2>
<pre><code>  use AnyEvent;
  use AnyEvent::RipeRedis;
  my $redis = AnyEvent::RipeRedis-&gt;new(
    host     =&gt; 'localhost',
    port     =&gt; 6379,
    password =&gt; 'yourpass',
  );
  my $cv = AE::cv;
  $redis-&gt;set( 'foo', 'bar',
    sub {
      my $err = $_[1];
      if ( defined $err ) {
        warn $err-&gt;message . "\n";
        $cv-&gt;send;
        return;
      }
      $redis-&gt;get( 'foo',
        sub {
          my $reply = shift;
          my $err   = shift;
          if ( defined $err ) {
            warn $err-&gt;message . "\n";
            $cv-&gt;send;
            return;
          }
          print "$reply\n";
          $cv-&gt;send;
        }
      );
    }
  );
  $cv-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>AnyEvent::RipeRedis is flexible non-blocking Redis client. Supports subscriptions, transactions and can automaticaly restore connection after failure.</p>
<p>Requires Redis 1.2 or higher, and any supported event loop.</p> <h2>CONSTRUCTOR</h2> <h3>new( %params )</h3>
<pre>  my $redis = AnyEvent::RipeRedis-&gt;new(
    host               =&gt; 'localhost',
    port               =&gt; 6379,
    password           =&gt; 'yourpass',
    database           =&gt; 7,
    connection_timeout =&gt; 5,
    read_timeout       =&gt; 5,
    lazy               =&gt; 1,
    reconnect_interval =&gt; 5,
    on_connect =&gt; sub {
      # handling...
    },
    on_disconnect =&gt; sub {
      # handling...
    },
    on_error =&gt; sub {
      my $err = shift;
      # error handling...
    },
  );
</pre>
<dl> 
<dt>host =&gt; $host</dt> 
<dd>Server hostname (default: 127.0.0.1)</dd> 
<dt>port =&gt; $port</dt> 
<dd>Server port (default: 6379)</dd> 
<dt>password =&gt; $password</dt> 
<dd>If the password is specified, the &quot;AUTH&quot; command is sent to the server after connection.</dd> 
<dt>database =&gt; $index</dt> 
<dd>Database index. If the index is specified, the client switches to the specified database after connection. You can also switch to another database after connection by using &quot;SELECT&quot; command. The client remembers last selected database after reconnection and switches to it automaticaly. <p>The default database index is 0.</p> </dd> 
<dt>utf8 =&gt; $boolean</dt> 
<dd>If enabled, all strings will be converted to UTF-8 before sending to the server, and all results will be decoded from UTF-8. <p>Enabled by default.</p> </dd> 
<dt>connection_timeout =&gt; $fractional_seconds</dt> 
<dd>Specifies connection timeout. If the client could not connect to the server after specified timeout, the &quot;on_error&quot; callback is called with the &quot;E_CANT_CONN&quot; error. The timeout specifies in seconds and can contain a fractional part.  <pre>  connection_timeout =&gt; 10.5,
    </pre> <p>By default the client use kernel's connection timeout.</p> </dd> 
<dt>read_timeout =&gt; $fractional_seconds</dt> 
<dd>Specifies read timeout. If the client could not receive a reply from the server after specified timeout, the client close connection and call the &quot;on_error&quot; callback with the &quot;E_READ_TIMEDOUT&quot; error. The timeout is specifies in seconds and can contain a fractional part.  <pre>  read_timeout =&gt; 3.5,
    </pre> <p>Not set by default.</p> </dd> 
<dt>lazy =&gt; $boolean</dt> 
<dd>If enabled, the connection establishes at time when you will send the first command to the server. By default the connection establishes after calling of the &quot;new&quot; method. <p>Disabled by default.</p> </dd> 
<dt>reconnect =&gt; $boolean</dt> 
<dd>If the connection to the server was lost and the parameter &quot;reconnect&quot; is TRUE (default), the client will try to restore the connection when you execute next command. The client will try to reconnect only once and, if attempt fails, the error object is passed to command callback. If you need several attempts of the reconnection, you must retry a command from the callback as many times, as you need. Such behavior allows to control reconnection procedure. <p>Enabled by default.</p> </dd> 
<dt>reconnect_interval =&gt; $fractional_seconds</dt> 
<dd>If the parameter is specified, the client will try to reconnect only after this interval. Commands executed between reconnections will be queued.  <pre>  reconnect_interval =&gt; 5,
    </pre> <p>Not set by default.</p> </dd> 
<dt>handle_params =&gt; \%params</dt> 
<dd>Specifies AnyEvent::Handle parameters.  <pre>  handle_params =&gt; {
    autocork =&gt; 1,
    linger   =&gt; 60,
  }
    </pre> <p>Enabling of the &quot;autocork&quot; parameter can improve performance. See documentation on AnyEvent::Handle for more information.</p> </dd> 
<dt>on_connect =&gt; $cb-&gt;()</dt> 
<dd>The &quot;on_connect&quot; callback is called when the connection is successfully established. <p>Not set by default.</p> </dd> 
<dt>on_disconnect =&gt; $cb-&gt;()</dt> 
<dd>The &quot;on_disconnect&quot; callback is called when the connection is closed by any reason. <p>Not set by default.</p> </dd> 
<dt>on_error =&gt; $cb-&gt;( $err )</dt> 
<dd>The &quot;on_error&quot; callback is called when occurred an error, which was affected on entire client (e. g. connection error or authentication error). Also the &quot;on_error&quot; callback is called on command errors if the command callback is not specified. If the &quot;on_error&quot; callback is not specified, the client just print an error messages to &quot;STDERR&quot;.</dd>
</dl> <h2>COMMAND EXECUTION</h2> <h3>&lt;command&gt;( [ @args ] [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>To execute the command you must call specific method with corresponding name. The reply to the command is passed to the callback in first argument. If any error occurred during the command execution, the error object is passed to the callback in second argument. Error object is the instance of the class AnyEvent::RipeRedis::Error.</p>
<p>The command callback is optional. If it is not specified and any error occurred, the &quot;on_error&quot; callback of the client is called.</p>
<p>The full list of the Redis commands can be found here: &lt;http://redis.io/commands&gt;.</p>

<pre>  $redis-&gt;get( 'foo',
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        my $err_msg  = $err-&gt;message;
        my $err_code = $err-&gt;code;
        # error handling...
        return;
      }
      print &quot;$reply\n&quot;;
    }
  );
  $redis-&gt;lrange( 'list', 0, -1,
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        my $err_msg  = $err-&gt;message;
        my $err_code = $err-&gt;code;
        # error handling...
        return;
      }
      foreach my $value ( @{$reply}  ) {
        print &quot;$value\n&quot;;
      }
    }
  );
  $redis-&gt;incr( 'counter' );
</pre>
<p>You can execute multi-word commands like this:</p>

<pre>  $redis-&gt;client_getname(
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        my $err_msg  = $err-&gt;message;
        my $err_code = $err-&gt;code;
        # error handling...
        return;
      }
      print &quot;$reply\n&quot;;
    }
  );
</pre> <h3>execute( $command, [ @args ] [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>An alternative method to execute commands. In some cases it can be more convenient.</p>

<pre>  $redis-&gt;execute( 'get', 'foo',
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        my $err_msg  = $err-&gt;message;
        my $err_code = $err-&gt;code;
        return;
      }
      print &quot;$reply\n&quot;;
    }
  );
</pre> <h2>TRANSACTIONS</h2>
<p>The detailed information about the Redis transactions can be found here: &lt;http://redis.io/topics/transactions&gt;.</p> <h3>multi( [ $cb-&gt;( $reply, $err ) ] )</h3>
<p>Marks the start of a transaction block. Subsequent commands will be queued for atomic execution using &quot;EXEC&quot;.</p> <h3>exec( [ $cb-&gt;( $reply, $err ) ] )</h3>
<p>Executes all previously queued commands in a transaction and restores the connection state to normal. When using &quot;WATCH&quot;, &quot;EXEC&quot; will execute commands only if the watched keys were not modified.</p>
<p>If during a transaction at least one command fails, to the callback will be passed error object, and the reply will be contain nested error objects for every failed command.</p>

<pre>  $redis-&gt;multi();
  $redis-&gt;set( 'foo', 'string' );
  $redis-&gt;incr('foo');    # causes an error
  $redis-&gt;exec(
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        my $err_msg  = $err-&gt;message();
        my $err_code = $err-&gt;code();
        if ( defined $reply ) {
          foreach my $nested_reply ( @{$reply} ) {
            if ( ref($nested_reply) eq 'AnyEvent::RipeRedis::Error' ) {
              my $nested_err_msg  = $nested_reply-&gt;message();
              my $nested_err_code = $nested_reply-&gt;code();
              # error handling...
            }
          }
          return;
        }
        # error handling...
        return;
      }
      # reply handling...
    },
  );
</pre> <h3>discard( [ $cb-&gt;( $reply, $err ) ] )</h3>
<p>Flushes all previously queued commands in a transaction and restores the connection state to normal.</p>
<p>If &quot;WATCH&quot; was used, &quot;DISCARD&quot; unwatches all keys.</p> <h3>watch( @keys [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>Marks the given keys to be watched for conditional execution of a transaction.</p> <h3>unwatch( [ $cb-&gt;( $reply, $err ) ] )</h3>
<p>Forget about all watched keys.</p> <h2>SUBSCRIPTIONS</h2>
<p>Once the client enters the subscribed state it is not supposed to issue any other commands, except for additional &quot;SUBSCRIBE&quot;, &quot;PSUBSCRIBE&quot;, &quot;UNSUBSCRIBE&quot;, &quot;PUNSUBSCRIBE&quot; and &quot;QUIT&quot; commands.</p>
<p>The detailed information about Redis Pub/Sub can be found here: &lt;http://redis.io/topics/pubsub&gt;</p> <h3>subscribe( @channels, ( $cb-&gt;( $msg, $channel ) | \%cbs ) )</h3>
<p>Subscribes the client to the specified channels.</p>
<p>Method can accept two callbacks: &quot;on_reply&quot; and &quot;on_message&quot;. The &quot;on_reply&quot; callback is called when subscription to all specified channels will be activated. In first argument to the callback is passed the number of channels we are currently subscribed. If subscription to specified channels was lost, the &quot;on_reply&quot; callback is called with the error object in the second argument.</p>
<p>The &quot;on_message&quot; callback is called on every published message. If the &quot;subscribe&quot; method is called with one callback, this callback will be act as &quot;on_message&quot; callback.</p>

<pre>  $redis-&gt;subscribe( qw( foo bar ),
    { on_reply =&gt; sub {
        my $channels_num = shift;
        my $err          = shift;
        if ( defined $err ) {
          # error handling...
          return;
        }
        # reply handling...
      },
      on_message =&gt; sub {
        my $msg     = shift;
        my $channel = shift;
        # message handling...
      },
    }
  );
  $redis-&gt;subscribe( qw( foo bar ),
    sub {
      my $msg     = shift;
      my $channel = shift;
      # message handling...
    }
  );
</pre> <h3>psubscribe( @patterns, ( $cb-&gt;( $msg, $pattern, $channel ) | \%cbs ) )</h3>
<p>Subscribes the client to the given patterns. See subscribe() method for details.</p>

<pre>  $redis-&gt;psubscribe( qw( foo_* bar_* ),
    { on_reply =&gt; sub {
        my $channels_num = shift;
        my $err          = shift;
        if ( defined $err ) {
          # error handling...
          return;
        }
        # reply handling...
      },
      on_message =&gt; sub {
        my $msg     = shift;
        my $pattern = shift;
        my $channel = shift;
        # message handling...
      },
    }
  );
  $redis-&gt;psubscribe( qw( foo_* bar_* ),
    sub {
      my $msg     = shift;
      my $pattern = shift;
      my $channel = shift;
      # message handling...
    }
  );
</pre> <h3>publish( $channel, $message [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>Posts a message to the given channel.</p> <h3>unsubscribe( [ @channels ] [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>Unsubscribes the client from the given channels, or from all of them if none is given. In first argument to the callback is passed the number of channels we are currently subscribed or zero if we were unsubscribed from all channels.</p>

<pre>  $redis-&gt;unsubscribe( qw( foo bar ),
    sub {
      my $channels_num = shift;
      my $err          = shift;
      if ( defined $err ) {
        # error handling...
        return;
      }
      # reply handling...
    }
  );
</pre> <h3>punsubscribe( [ @patterns ] [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>Unsubscribes the client from the given patterns, or from all of them if none is given. See unsubscribe() method for details.</p>

<pre>  $redis-&gt;punsubscribe( qw( foo_* bar_* ),
    sub {
      my $channels_num = shift;
      my $err          = shift;
      if ( defined $err ) {
        # error handling...
        return;
      }
      # reply handling...
    }
  );
</pre> <h2>CONNECTION VIA UNIX-SOCKET</h2>
<p>Redis 2.2 and higher support connection via UNIX domain socket. To connect via a UNIX-socket in the parameter &quot;host&quot; you have to specify &quot;unix/&quot;, and in the parameter &quot;port&quot; you have to specify the path to the socket.</p>

<pre>  my $redis = AnyEvent::RipeRedis-&gt;new(
    host =&gt; 'unix/',
    port =&gt; '/tmp/redis.sock',
  );
</pre> <h2>LUA SCRIPTS EXECUTION</h2>
<p>Redis 2.6 and higher support execution of Lua scripts on the server side. To execute a Lua script you can send one of the commands &quot;EVAL&quot; or &quot;EVALSHA&quot;, or use the special method eval_cached().</p> <h3>eval_cached( $script, $keys_num [, @keys ] [, @args ] [, $cb-&gt;( $reply, $err ) ] ] );</h3>
<p>When you call the eval_cached() method, the client first generate a SHA1 hash for a Lua script and cache it in memory. Then the client optimistically send the &quot;EVALSHA&quot; command under the hood. If the &quot;E_NO_SCRIPT&quot; error will be returned, the client send the &quot;EVAL&quot; command.</p>
<p>If you call the eval_cached() method with the same Lua script, client don not generate a SHA1 hash for this script repeatedly, it gets a hash from the cache instead.</p>

<pre>  $redis-&gt;eval_cached( 'return { KEYS[1], KEYS[2], ARGV[1], ARGV[2] }',
      2, 'key1', 'key2', 'first', 'second',
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        # error handling...
        return;
      }
      foreach my $value ( @{$reply}  ) {
        print &quot;$value\n&quot;;
      }
    }
  );
</pre>
<p>Be care, passing a different Lua scripts to eval_cached() method every time cause memory leaks.</p>
<p>If Lua script returns multi-bulk reply with at least one error reply, to the callback will be passed error object, and the reply will be contain nested error objects.</p>

<pre>  $redis-&gt;eval_cached( &quot;return { 'foo', redis.error_reply( 'Error.' ) }&quot;, 0,
    sub {
      my $reply = shift;
      my $err   = shift;
      if ( defined $err ) {
        my $err_msg  = $err-&gt;message;
        my $err_code = $err-&gt;code;
        if ( defined $reply ) {
          foreach my $nested_reply ( @{$reply} ) {
            if ( ref($nested_reply) eq 'AnyEvent::RipeRedis::Error' ) {
              my $nested_err_msg  = $nested_reply-&gt;message();
              my $nested_err_code = $nested_reply-&gt;code();
              # error handling...
            }
          }
        }
        # error handling...
        return;
      }
      # reply handling...
    }
  );
</pre> <h2>ERROR CODES</h2>
<p>Every error object, passed to callback, contain error code, which can be used for programmatic handling of errors. AnyEvent::RipeRedis provides constants for error codes. They can be imported and used in expressions.</p>

<pre>  use AnyEvent::RipeRedis qw( :err_codes );
</pre>
<dl> 
<dt>E_CANT_CONN</dt> 
<dd>Can't connect to the server. All operations were aborted.</dd> 
<dt>E_LOADING_DATASET</dt> 
<dd>Redis is loading the dataset in memory.</dd> 
<dt>E_IO</dt> 
<dd>Input/Output operation error. The connection to the Redis server was closed and all operations were aborted.</dd> 
<dt>E_CONN_CLOSED_BY_REMOTE_HOST</dt> 
<dd>The connection closed by remote host. All operations were aborted.</dd> 
<dt>E_CONN_CLOSED_BY_CLIENT</dt> 
<dd>Connection closed by client prematurely. Uncompleted operations were aborted.</dd> 
<dt>E_NO_CONN</dt> 
<dd>No connection to the Redis server. Connection was lost by any reason on previous operation.</dd> 
<dt>E_OPRN_ERROR</dt> 
<dd>Operation error. For example, wrong number of arguments for a command.</dd> 
<dt>E_UNEXPECTED_DATA</dt> 
<dd>The client received unexpected reply from the server. The connection to the Redis server was closed and all operations were aborted.</dd> 
<dt>E_READ_TIMEDOUT</dt> 
<dd>Read timed out. The connection to the Redis server was closed and all operations were aborted.</dd>
</dl>
<p>Error codes available since Redis 2.6.</p>
<dl> 
<dt>E_NO_SCRIPT</dt> 
<dd>No matching script. Use the &quot;EVAL&quot; command.</dd> 
<dt>E_BUSY</dt> 
<dd>Redis is busy running a script. You can only call &quot;SCRIPT KILL&quot; or &quot;SHUTDOWN NOSAVE&quot;.</dd> 
<dt>E_NOT_BUSY</dt> 
<dd>No scripts in execution right now.</dd> 
<dt>E_MASTER_DOWN</dt> 
<dd>Link with MASTER is down and slave-serve-stale-data is set to 'no'.</dd> 
<dt>E_MISCONF</dt> 
<dd>Redis is configured to save RDB snapshots, but is currently not able to persist on disk. Commands that may modify the data set are disabled. Please check Redis logs for details about the error.</dd> 
<dt>E_READONLY</dt> 
<dd>You can't write against a read only slave.</dd> 
<dt>E_OOM</dt> 
<dd>Command not allowed when used memory &gt; 'maxmemory'.</dd> 
<dt>E_EXEC_ABORT</dt> 
<dd>Transaction discarded because of previous errors.</dd>
</dl>
<p>Error codes available since Redis 2.8.</p>
<dl> 
<dt>E_NO_AUTH</dt> 
<dd>Authentication required.</dd> 
<dt>E_WRONG_TYPE</dt> 
<dd>Operation against a key holding the wrong kind of value.</dd> 
<dt>E_NO_REPLICAS</dt> 
<dd>Not enough good slaves to write.</dd> 
<dt>E_BUSY_KEY</dt> 
<dd>Target key name already exists.</dd>
</dl>
<p>Error codes available since Redis 3.0.</p>
<dl> 
<dt>E_CROSS_SLOT</dt> 
<dd>Keys in request don't hash to the same slot.</dd> 
<dt>E_TRY_AGAIN</dt> 
<dd>Multiple keys request during rehashing of slot.</dd> 
<dt>E_ASK</dt> 
<dd>Redirection required. For more information see: &lt;http://redis.io/topics/cluster-spec&gt;</dd> 
<dt>E_MOVED</dt> 
<dd>Redirection required. For more information see: &lt;http://redis.io/topics/cluster-spec&gt;</dd> 
<dt>E_CLUSTER_DOWN</dt> 
<dd>The cluster is down or hash slot not served.</dd>
</dl> <h2>DISCONNECTION</h2>
<p>When the connection to the server is no longer needed you can close it in three ways: call the method disconnect(), send the &quot;QUIT&quot; command or you can just &quot;forget&quot; any references to an AnyEvent::RipeRedis object, but in this case the client object is destroyed without calling any callbacks, including the &quot;on_disconnect&quot; callback, to avoid an unexpected behavior.</p> <h3><b>disconnect()</b></h3>
<p>The method for synchronous disconnection. All uncompleted operations will be aborted.</p> <h3>quit( [ $cb-&gt;( $reply, $err ) ] )</h3>
<p>The method for asynchronous disconnection.</p> <h2>OTHER METHODS</h2> <h3>info( [ $section ] [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>Gets and parses information and statistics about the server. The result is passed to callback as a hash reference.</p>
<p>More information about &quot;INFO&quot; command can be found here: &lt;http://redis.io/commands/info&gt;</p> <h3><b>host()</b></h3>
<p>Gets current host of the client.</p> <h3><b>port()</b></h3>
<p>Gets current port of the client.</p> <h3>select( $index, [, $cb-&gt;( $reply, $err ) ] )</h3>
<p>Selects the database by numeric index.</p> <h3><b>database()</b></h3>
<p>Gets selected database index.</p> <h3>utf8( [ $boolean ] )</h3>
<p>Enables or disables UTF-8 mode.</p> <h3>connection_timeout( [ $fractional_seconds ] )</h3>
<p>Gets or sets the &quot;connection_timeout&quot; of the client. The &quot;undef&quot; value resets the &quot;connection_timeout&quot; to default value.</p> <h3>read_timeout( [ $fractional_seconds ] )</h3>
<p>Gets or sets the &quot;read_timeout&quot; of the client.</p> <h3>reconnect( [ $boolean ] )</h3>
<p>Enables or disables reconnection mode of the client.</p> <h3>reconnect_interval( [ $fractional_seconds ] )</h3>
<p>Gets or sets &quot;reconnect_interval&quot; of the client.</p> <h3>on_connect( [ $callback ] )</h3>
<p>Gets or sets the &quot;on_connect&quot; callback.</p> <h3>on_disconnect( [ $callback ] )</h3>
<p>Gets or sets the &quot;on_disconnect&quot; callback.</p> <h3>on_error( [ $callback ] )</h3>
<p>Gets or sets the &quot;on_error&quot; callback.</p> <h2>SEE ALSO</h2>
<p>AnyEvent::RipeRedis::Cluster, AnyEvent, Redis::hiredis, Redis, RedisDB</p> <h2>AUTHOR</h2>
<p>Eugene Ponizovsky, &lt;ponizovsky@gmail.com&gt;</p>
<p>Sponsored by SMS Online, &lt;dev.opensource@sms-online.com&gt;</p> <h3>Special thanks</h3>
<ul> <li>Alexey Shrub</li> <li>Vadim Vlasov</li> <li>Konstantin Uvarin</li> <li>Ivan Kruglov</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012-2021, Eugene Ponizovsky, SMS Online. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
