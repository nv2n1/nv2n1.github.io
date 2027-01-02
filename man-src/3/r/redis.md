---
title: "Redis(3)"
name: "redis"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis/"
description: "Redis – Perl binding for Redis database"
---

<p>Redis – Perl binding for Redis database</p> <h2>VERSION</h2>
<p>version 2.000</p> <h2>SYNOPSIS</h2>
<pre><code>    ## Defaults to $ENV{REDIS_SERVER} or 127.0.0.1:6379
    my $redis = Redis-&gt;new;
    my $redis = Redis-&gt;new(server =&gt; 'redis.example.com:8080');
    ## Set the connection name (requires Redis 2.6.9)
    my $redis = Redis-&gt;new(
      server =&gt; 'redis.example.com:8080',
      name =&gt; 'my_connection_name',
    );
    my $generation = 0;
    my $redis = Redis-&gt;new(
      server =&gt; 'redis.example.com:8080',
      name =&gt; sub { "cache-$$-".++$generation },
    );
    ## Use UNIX domain socket
    my $redis = Redis-&gt;new(sock =&gt; '/path/to/socket');
    ## Connect to Redis over a secure SSL/TLS channel.  See
    ## IO::Socket::SSL documentation for more information
    ## about SSL_verify_mode parameter.
    my $redis = Redis-&gt;new(
        server =&gt; 'redis.tls.example.com:8080',
        ssl =&gt; 1,
        SSL_verify_mode =&gt; SSL_VERIFY_PEER,
    );
    ## Enable auto-reconnect
    ## Try to reconnect every 1s up to 60 seconds until success
    ## Die if you can't after that
    my $redis = Redis-&gt;new(reconnect =&gt; 60, every =&gt; 1_000_000);
    ## Try each 100ms up to 2 seconds (every is in microseconds)
    my $redis = Redis-&gt;new(reconnect =&gt; 2, every =&gt; 100_000);
    ## Enable connection timeout (in seconds)
    my $redis = Redis-&gt;new(cnx_timeout =&gt; 60);
    ## Enable read timeout (in seconds)
    my $redis = Redis-&gt;new(read_timeout =&gt; 0.5);
    ## Enable write timeout (in seconds)
    my $redis = Redis-&gt;new(write_timeout =&gt; 1.2);
    ## Connect via a list of Sentinels to a given service
    my $redis = Redis-&gt;new(sentinels =&gt; [ '127.0.0.1:12345' ], service =&gt; 'mymaster');
    ## Same, but with connection, read and write timeout on the sentinel hosts
    my $redis = Redis-&gt;new( sentinels =&gt; [ '127.0.0.1:12345' ], service =&gt; 'mymaster',
                            sentinels_cnx_timeout =&gt; 0.1,
                            sentinels_read_timeout =&gt; 1,
                            sentinels_write_timeout =&gt; 1,
                          );
    ## Use all the regular Redis commands, they all accept a list of
    ## arguments
    ## See https://redis.io/commands for full list
    $redis-&gt;get('key');
    $redis-&gt;set('key' =&gt; 'value');
    $redis-&gt;sort('list', 'DESC');
    $redis-&gt;sort(qw{list LIMIT 0 5 ALPHA DESC});
    ## Add a coderef argument to run a command in the background
    $redis-&gt;sort(qw{list LIMIT 0 5 ALPHA DESC}, sub {
      my ($reply, $error) = @_;
      die "Oops, got an error: $error\n" if defined $error;
      print "$_\n" for @$reply;
    });
    long_computation();
    $redis-&gt;wait_all_responses;
    ## or
    $redis-&gt;wait_one_response();
    ## Or run a large batch of commands in a pipeline
    my %hash = _get_large_batch_of_commands();
    $redis-&gt;hset('h', $_, $hash{$_}, sub {}) for keys %hash;
    $redis-&gt;wait_all_responses;
    ## Publish/Subscribe
    $redis-&gt;subscribe(
      'topic_1',
      'topic_2',
      sub {
        my ($message, $topic, $subscribed_topic) = @_
          ## $subscribed_topic can be different from topic if
          ## you use psubscribe() with wildcards
      }
    );
    $redis-&gt;psubscribe('nasdaq.*', sub {...});
    ## Blocks and waits for messages, calls subscribe() callbacks
    ##  ... forever
    my $timeout = 10;
    $redis-&gt;wait_for_messages($timeout) while 1;
    ##  ... until some condition
    my $keep_going = 1; ## other code will set to false to quit
    $redis-&gt;wait_for_messages($timeout) while $keep_going;
    $redis-&gt;publish('topic_1', 'message');</code></pre><h2>DESCRIPTION</h2>
<p>Pure perl bindings for &lt;https://redis.io/&gt;</p>
<p>This version supports protocol 2.x (multi-bulk) or later of Redis available at &lt;https://github.com/antirez/redis/&gt;.</p>
<p>This documentation lists commands which are exercised in test suite, but additional commands will work correctly since protocol specifies enough information to support almost all commands with same piece of code with a little help of &quot;AUTOLOAD&quot;.</p> <h2>PIPELINING</h2>
<p>Usually, running a command will wait for a response. However, if you're doing large numbers of requests, it can be more efficient to use what Redis calls <i>pipelining</i>: send multiple commands to Redis without waiting for a response, then wait for the responses that come in.</p>
<p>To use pipelining, add a coderef argument as the last argument to a command method call:</p>

<pre>  $r-&gt;set('foo', 'bar', sub {});
</pre>
<p>Pending responses to pipelined commands are processed in a single batch, as soon as at least one of the following conditions holds:</p>
<ul> <li>A non-pipelined (synchronous) command is called on the same connection</li> <li>A pub/sub subscription command (one of &quot;subscribe&quot;, &quot;unsubscribe&quot;, &quot;psubscribe&quot;, or &quot;punsubscribe&quot;) is about to be called on the same connection.</li> <li>One of &quot;wait_all_responses&quot; or &quot;wait_one_response&quot; methods is called explicitly.</li>
</ul>
<p>The coderef you supply to a pipelined command method is invoked once the response is available. It takes two arguments, $reply and $error. If $error is defined, it contains the text of an error reply sent by the Redis server. Otherwise, $reply is the non-error reply. For almost all commands, that means it's &quot;undef&quot;, or a defined but non-reference scalar, or an array ref of any of those; but see &quot;keys&quot;, &quot;info&quot;, and &quot;exec&quot;.</p>
<p>Note the contrast with synchronous commands, which throw an exception on receipt of an error reply, or return a non-error reply directly.</p>
<p>The fact that pipelined commands never throw an exception can be particularly useful for Redis transactions; see &quot;exec&quot;.</p> <h2>ENCODING</h2>
<p>There is no encoding feature anymore, it has been deprecated and finally removed. This module consider that any data sent to the Redis server is a binary data. And it doesn't do anything when getting data from the Redis server.</p>
<p>So, if you are working with character strings, you should pre-encode or post-decode it if needed !</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>    my $r = Redis-&gt;new; # $ENV{REDIS_SERVER} or 127.0.0.1:6379
    my $r = Redis-&gt;new( server =&gt; '192.168.0.1:6379', debug =&gt; 0 );
    my $r = Redis-&gt;new( server =&gt; '192.168.0.1:6379', encoding =&gt; undef );
    my $r = Redis-&gt;new( server =&gt; '192.168.0.1:6379', ssl =&gt; 1, SSL_verify_mode =&gt; SSL_VERIFY_PEER );
    my $r = Redis-&gt;new( sock =&gt; '/path/to/sock' );
    my $r = Redis-&gt;new( reconnect =&gt; 60, every =&gt; 5000 );
    my $r = Redis-&gt;new( password =&gt; 'boo' );
    my $r = Redis-&gt;new( on_connect =&gt; sub { my ($redis) = @_; ... } );
    my $r = Redis-&gt;new( name =&gt; 'my_connection_name' );
    my $r = Redis-&gt;new( name =&gt; sub { &quot;cache-for-$$&quot; });
    my $redis = Redis-&gt;new(sentinels =&gt; [ '127.0.0.1:12345', '127.0.0.1:23456' ],
                           service =&gt; 'mymaster');
    ## Connect via a list of Sentinels to a given service
    my $redis = Redis-&gt;new(sentinels =&gt; [ '127.0.0.1:12345' ], service =&gt; 'mymaster');
    ## Same, but with connection, read and write timeout on the sentinel hosts
    my $redis = Redis-&gt;new( sentinels =&gt; [ '127.0.0.1:12345' ], service =&gt; 'mymaster',
                            sentinels_cnx_timeout =&gt; 0.1,
                            sentinels_read_timeout =&gt; 1,
                            sentinels_write_timeout =&gt; 1,
                          );
</pre>
<p><i></i><i>&quot;server&quot;</i><i></i></p>
<p>The &quot;server&quot; parameter specifies the Redis server we should connect to, via TCP. Use the 'IP:PORT' format. If no &quot;server&quot; option is present, we will attempt to use the &quot;REDIS_SERVER&quot; environment variable. If neither of those options are present, it defaults to '127.0.0.1:6379'.</p>
<p>Alternatively you can use the &quot;sock&quot; parameter to specify the path of the UNIX domain socket where the Redis server is listening.</p>
<p>Alternatively you can use the &quot;sentinels&quot; parameter and the &quot;service&quot; parameter to specify a list of sentinels to contact and try to get the address of the given service name. &quot;sentinels&quot; must be an ArrayRef and &quot;service&quot; an Str.</p>
<p>The &quot;REDIS_SERVER&quot; can be used for UNIX domain sockets too. The following formats are supported:</p>
<ul> <li>/path/to/sock</li> <li>unix:/path/to/sock</li> <li>127.0.0.1:11011</li> <li>tcp:127.0.0.1:11011</li>
</ul>
<p><i></i><i>&quot;reconnect&quot;</i><i>, </i><i>&quot;every&quot;</i><i></i></p>
<p>The &quot;reconnect&quot; option enables auto-reconnection mode. If we cannot connect to the Redis server, or if a network write fails, we enter retry mode. We will try a new connection every &quot;every&quot; microseconds (1 ms by default), up-to &quot;reconnect&quot; seconds.</p>
<p>Be aware that read errors will always thrown an exception, and will not trigger a retry until the new command is sent.</p>
<p>If we cannot re-establish a connection after &quot;reconnect&quot; seconds, an exception will be thrown.</p>
<p><i></i><i>&quot;conservative_reconnect&quot;</i><i></i></p>
<p>&quot;conservative_reconnect&quot; option makes sure that reconnection is only attempted when no pending command is ongoing. For instance, if you're doing &quot;&lt;$redis-&quot;incr('key')&gt;&gt;, and if the server properly understood and processed the command, but the network connection is dropped just before the server replies : the command has been processed but the client doesn't know it. In this situation, if reconnect is enabled, the Redis client will reconnect and send the &quot;incr&quot; command *again*. If it succeeds, at the end the key as been incremented *two* times. To avoid this issue, you can set the &quot;conservative_reconnect&quot; option to a true value. In this case, the client will reconnect only if no request is pending. Otherwise it will die with the message: &quot;reconnect disabled while responses are pending and safe reconnect mode enabled&quot;.</p>
<p><i></i><i>&quot;cnx_timeout&quot;</i><i></i></p>
<p>The &quot;cnx_timeout&quot; option enables connection timeout. The Redis client will wait at most that number of seconds (can be fractional) before giving up connecting to a server.</p>
<p><i></i><i>&quot;sentinels_cnx_timeout&quot;</i><i></i></p>
<p>The &quot;sentinels_cnx_timeout&quot; option enables sentinel connection timeout. When using the sentinels feature, Redis client will wait at most that number of seconds (can be fractional) before giving up connecting to a sentinel. <b>Default</b>: 0.1</p>
<p><i></i><i>&quot;read_timeout&quot;</i><i></i></p>
<p>The &quot;read_timeout&quot; option enables read timeout. The Redis client will wait at most that number of seconds (can be fractional) before giving up when reading from the server.</p>
<p><i></i><i>&quot;sentinels_read_timeout&quot;</i><i></i></p>
<p>The &quot;sentinels_read_timeout&quot; option enables sentinel read timeout. When using the sentinels feature, the Redis client will wait at most that number of seconds (can be fractional) before giving up when reading from a sentinel server. <b>Default</b>: 1</p>
<p><i></i><i>&quot;write_timeout&quot;</i><i></i></p>
<p>The &quot;write_timeout&quot; option enables write timeout. The Redis client will wait at most that number of seconds (can be fractional) before giving up when reading from the server.</p>
<p><i></i><i>&quot;sentinels_write_timeout&quot;</i><i></i></p>
<p>The &quot;sentinels_write_timeout&quot; option enables sentinel write timeout. When using the sentinels feature, the Redis client will wait at most that number of seconds (can be fractional) before giving up when reading from a sentinel server. <b>Default</b>: 1</p>
<p><i></i><i>&quot;password&quot;</i><i></i></p>
<p>If your Redis server requires authentication, you can use the &quot;password&quot; attribute. After each established connection (at the start or when reconnecting), the Redis &quot;AUTH&quot; command will be send to the server. If the password is wrong, an exception will be thrown and reconnect will be disabled.</p>
<p><i></i><i>&quot;on_connect&quot;</i><i></i></p>
<p>You can also provide a code reference that will be immediately after each successful connection. The &quot;on_connect&quot; attribute is used to provide the code reference, and it will be called with the first parameter being the Redis object.</p>
<p><i></i><i>&quot;no_auto_connect_on_new&quot;</i><i></i></p>
<p>You can also provide &quot;no_auto_connect_on_new&quot; in which case &quot;new&quot; won't call &quot;$obj-&gt;connect&quot; for you implicitly, you'll have to do that yourself. This is useful for figuring out how long connection setup takes so you can configure the &quot;cnx_timeout&quot; appropriately.</p>
<p><i></i><i>&quot;no_sentinels_list_update&quot;</i><i></i></p>
<p>You can also provide &quot;no_sentinels_list_update&quot;. By default (that is, without this option), when successfully contacting a sentinel server, the Redis client will ask it for the list of sentinels known for the given service, and merge it with its list of sentinels (in the &quot;sentinels&quot; attribute). You can disable this behavior by setting &quot;no_sentinels_list_update&quot; to a true value.</p>
<p><i></i><i>&quot;name&quot;</i><i></i></p>
<p>You can also set a name for each connection. This can be very useful for debugging purposes, using the &quot;CLIENT LIST&quot; command. To set a connection name, use the &quot;name&quot; parameter. You can use both a scalar value or a CodeRef. If the latter, it will be called after each connection, with the Redis object, and it should return the connection name to use. If it returns a undefined value, Redis will not set the connection name.</p>
<p>Please note that there are restrictions on the name you can set, the most important of which is, no spaces. See the CLIENT SETNAME documentation &lt;https://redis.io/commands/client-setname&gt; for all the juicy details. This feature is safe to use with all versions of Redis servers. If &quot;CLIENT SETNAME&quot; support is not available (Redis servers 2.6.9 and above only), the name parameter is ignored.</p>
<p><i></i><i>&quot;ssl&quot;</i><i></i></p>
<p>You can connect to Redis over SSL/TLS by setting this flag if the target Redis server or cluster has been setup to support SSL/TLS. This requires IO::Socket::SSL to be installed on the client. It's off by default.</p>
<p><i></i><i>&quot;SSL_verify_mode&quot;</i><i></i></p>
<p>This parameter will be applied when &quot;ssl&quot; flag is set. It sets the verification mode for the peer certificate. It's compatible with the parameter with the same name in IO::Socket::SSL.</p>
<p><i></i><i>&quot;debug&quot;</i><i></i></p>
<p>The &quot;debug&quot; parameter enables debug information to STDERR, including all interactions with the server. You can also enable debug with the &quot;REDIS_DEBUG&quot; environment variable.</p> <h2>CONNECTION HANDLING</h2> <h3>connect</h3>
<pre>  $r-&gt;connect;
</pre>
<p>Connects to the Redis server. This is done by default when the obect is constructed using &quot;new()&quot;, unless &quot;no_auto_connect_on_new&quot; has been set. See this option in the &quot;new()&quot; constructor.</p> <h3>quit</h3>
<pre>  $r-&gt;quit;
</pre>
<p>Closes the connection to the server. The &quot;quit&quot; method does not support pipelined operation.</p> <h3>ping</h3>
<pre>  $r-&gt;ping || die &quot;no server?&quot;;
</pre>
<p>The &quot;ping&quot; method does not support pipelined operation.</p> <h2>PIPELINE MANAGEMENT</h2> <h3>wait_all_responses</h3>
<p>Waits until all pending pipelined responses have been received, and invokes the pipeline callback for each one. See &quot;PIPELINING&quot;.</p> <h3>wait_one_response</h3>
<p>Waits until the first pending pipelined response has been received, and invokes its callback. See &quot;PIPELINING&quot;.</p> <h2>PUBLISH/SUBSCRIBE COMMANDS</h2>
<p>When one of &quot;subscribe&quot; or &quot;psubscribe&quot; is used, the Redis object will enter <i>PubSub</i> mode. When in <i>PubSub</i> mode only commands in this section, plus &quot;quit&quot;, will be accepted.</p>
<p>If you plan on using PubSub and other Redis functions, you should use two Redis objects, one dedicated to PubSub and the other for regular commands.</p>
<p>All Pub/Sub commands receive a callback as the last parameter. This callback receives three arguments:</p>
<ul> <li>The published message.</li> <li>The topic over which the message was sent.</li> <li>The subscribed topic that matched the topic for the message. With &quot;subscribe&quot; these last two are the same, always. But with &quot;psubscribe&quot;, this parameter tells you the pattern that matched.</li>
</ul>
<p>See the Pub-Sub notes &lt;https://redis.io/topics/pubsub&gt; for more information about the messages you will receive on your callbacks after each &quot;subscribe&quot;, &quot;unsubscribe&quot;, &quot;psubscribe&quot; and &quot;punsubscribe&quot;.</p> <h3>publish</h3>
<pre>  $r-&gt;publish($topic, $message);
</pre>
<p>Publishes the $message to the $topic.</p> <h3>subscribe</h3>
<pre>  $r-&gt;subscribe(
      @topics_to_subscribe_to,
      my $savecallback = sub {
        my ($message, $topic, $subscribed_topic) = @_;
        ...
      },
  );
</pre>
<p>Subscribe one or more topics. Messages published into one of them will be received by Redis, and the specified callback will be executed.</p> <h3>unsubscribe</h3>
<pre>  $r-&gt;unsubscribe(@topic_list, $savecallback);
</pre>
<p>Stops receiving messages via $savecallback for all the topics in @topic_list. <b>WARNING:</b> it is important that you give the same calleback that you used for subscribtion. The value of the CodeRef must be the same, as this is how internally the code identifies it.</p> <h3>psubscribe</h3>
<pre>  my @topic_matches = ('prefix1.*', 'prefix2.*');
  $r-&gt;psubscribe(@topic_matches, my $savecallback = sub { my ($m, $t, $s) = @_; ... });
</pre>
<p>Subscribes a pattern of topics. All messages to topics that match the pattern will be delivered to the callback.</p> <h3>punsubscribe</h3>
<pre>  my @topic_matches = ('prefix1.*', 'prefix2.*');
  $r-&gt;punsubscribe(@topic_matches, $savecallback);
</pre>
<p>Stops receiving messages via $savecallback for all the topics pattern matches in @topic_list. <b>WARNING:</b> it is important that you give the same calleback that you used for subscribtion. The value of the CodeRef must be the same, as this is how internally the code identifies it.</p> <h3>is_subscriber</h3>
<pre>  if ($r-&gt;is_subscriber) { say &quot;We are in Pub/Sub mode!&quot; }
</pre>
<p>Returns true if we are in <i>Pub/Sub</i> mode.</p> <h3>wait_for_messages</h3>
<pre>  my $keep_going = 1; ## Set to false somewhere to leave the loop
  my $timeout = 5;
  $r-&gt;wait_for_messages($timeout) while $keep_going;
</pre>
<p>Blocks, waits for incoming messages and delivers them to the appropriate callbacks.</p>
<p>Requires a single parameter, the number of seconds to wait for messages. Use 0 to wait for ever. If a positive non-zero value is used, it will return after that amount of seconds without a single notification.</p>
<p>Please note that the timeout is not a commitment to return control to the caller at most each &quot;timeout&quot; seconds, but more a idle timeout, were control will return to the caller if Redis is idle (as in no messages were received during the timeout period) for more than &quot;timeout&quot; seconds.</p>
<p>The &quot;wait_for_messages&quot; call returns the number of messages processed during the run.</p> <h2>IMPORTANT NOTES ON METHODS</h2> <h3>methods that return multiple values</h3>
<p>When a method returns more than one value, it checks the context and returns either a list of values or an ArrayRef.</p> <h3>transaction-handling methods</h3>
<p><b>Warning:</b> the behaviour of the TRANSACTIONS commands when combined with pipelining is still under discussion, and you should <b>NOT</b> use them at the same time just now.</p>
<p>You can follow the discussion to see the open issues with this &lt;https://github.com/PerlRedis/perl-redis/issues/17&gt;.</p> <h3>exec</h3>
<pre>  my @individual_replies = $r-&gt;exec;
</pre>
<p>&quot;exec&quot; has special behaviour when run in a pipeline: the $reply argument to the pipeline callback is an array ref whose elements are themselves &quot;[$reply, $error]&quot; pairs. This means that you can accurately detect errors yielded by any command in the transaction, and without any exceptions being thrown.</p> <h3>keys</h3>
<pre>  my @keys = $r-&gt;keys( '*glob_pattern*' );
  my $keys = $r-&gt;keys( '*glob_pattern*' ); # count of matching keys
</pre>
<p>Note that synchronous &quot;keys&quot; calls in a scalar context return the number of matching keys (not an array ref of matching keys as you might expect). This does not apply in pipelined mode: assuming the server returns a list of keys, as expected, it is always passed to the pipeline callback as an array ref.</p> <h3>hashes</h3>
<p>Hashes in Redis cannot be nested as in perl, if you want to store a nested hash, you need to serialize the hash first. If you want to have a named hash, you can use Redis-hashes. You will find an example in the tests of this module t/01-basic.t</p> <h3>eval</h3>
<p>Note that this commands sends the Lua script every time you call it. See &quot;evalsha&quot; and &quot;script_load&quot; for an alternative.</p> <h3>info</h3>
<pre>  my $info_hash = $r-&gt;info;
</pre>
<p>The &quot;info&quot; method is unique in that it decodes the server's response into a hashref, if possible. This decoding happens in both synchronous and pipelined modes.</p> <h2>KEYS</h2> <h3>del</h3>
<pre>  $r-&gt;del(key [key ...])
</pre>
<p>Delete a key (see &lt;https://redis.io/commands/del&gt;)</p> <h3>dump</h3>
<pre>  $r-&gt;dump(key)
</pre>
<p>Return a serialized version of the value stored at the specified key. (see &lt;https://redis.io/commands/dump&gt;)</p> <h3>exists</h3>
<pre>  $r-&gt;exists(key)
</pre>
<p>Determine if a key exists (see &lt;https://redis.io/commands/exists&gt;)</p> <h3>expire</h3>
<pre>  $r-&gt;expire(key, seconds)
</pre>
<p>Set a key's time to live in seconds (see &lt;https://redis.io/commands/expire&gt;)</p> <h3>expireat</h3>
<pre>  $r-&gt;expireat(key, timestamp)
</pre>
<p>Set the expiration for a key as a UNIX timestamp (see &lt;https://redis.io/commands/expireat&gt;)</p> <h3>keys</h3>
<pre>  $r-&gt;keys(pattern)
</pre>
<p>Find all keys matching the given pattern (see &lt;https://redis.io/commands/keys&gt;)</p> <h3>migrate</h3>
<pre>  $r-&gt;migrate(host, port, key, destination-db, timeout, [COPY], [REPLACE])
</pre>
<p>Atomically transfer a key from a Redis instance to another one. (see &lt;https://redis.io/commands/migrate&gt;)</p> <h3>move</h3>
<pre>  $r-&gt;move(key, db)
</pre>
<p>Move a key to another database (see &lt;https://redis.io/commands/move&gt;)</p> <h3>object</h3>
<pre>  $r-&gt;object(subcommand, [arguments [arguments ...]])
</pre>
<p>Inspect the internals of Redis objects (see &lt;https://redis.io/commands/object&gt;)</p> <h3>persist</h3>
<pre>  $r-&gt;persist(key)
</pre>
<p>Remove the expiration from a key (see &lt;https://redis.io/commands/persist&gt;)</p> <h3>pexpire</h3>
<pre>  $r-&gt;pexpire(key, milliseconds)
</pre>
<p>Set a key's time to live in milliseconds (see &lt;https://redis.io/commands/pexpire&gt;)</p> <h3>pexpireat</h3>
<pre>  $r-&gt;pexpireat(key, milliseconds-timestamp)
</pre>
<p>Set the expiration for a key as a UNIX timestamp specified in milliseconds (see &lt;https://redis.io/commands/pexpireat&gt;)</p> <h3>pttl</h3>
<pre>  $r-&gt;pttl(key)
</pre>
<p>Get the time to live for a key in milliseconds (see &lt;https://redis.io/commands/pttl&gt;)</p> <h3>randomkey</h3>
<pre>  $r-&gt;randomkey()
</pre>
<p>Return a random key from the keyspace (see &lt;https://redis.io/commands/randomkey&gt;)</p> <h3>rename</h3>
<pre>  $r-&gt;rename(key, newkey)
</pre>
<p>Rename a key (see &lt;https://redis.io/commands/rename&gt;)</p> <h3>renamenx</h3>
<pre>  $r-&gt;renamenx(key, newkey)
</pre>
<p>Rename a key, only if the new key does not exist (see &lt;https://redis.io/commands/renamenx&gt;)</p> <h3>restore</h3>
<pre>  $r-&gt;restore(key, ttl, serialized-value)
</pre>
<p>Create a key using the provided serialized value, previously obtained using DUMP. (see &lt;https://redis.io/commands/restore&gt;)</p> <h3>scan</h3>
<pre>  $r-&gt;scan(cursor, [MATCH pattern], [COUNT count])
</pre>
<p>Incrementally iterate the keys space (see &lt;https://redis.io/commands/scan&gt;)</p> <h3>sort</h3>
<pre>  $r-&gt;sort(key, [BY pattern], [LIMIT offset count], [GET pattern [GET pattern ...]], [ASC|DESC], [ALPHA], [STORE destination])
</pre>
<p>Sort the elements in a list, set or sorted set (see &lt;https://redis.io/commands/sort&gt;)</p> <h3>ttl</h3>
<pre>  $r-&gt;ttl(key)
</pre>
<p>Get the time to live for a key (see &lt;https://redis.io/commands/ttl&gt;)</p> <h3>type</h3>
<pre>  $r-&gt;type(key)
</pre>
<p>Determine the type stored at key (see &lt;https://redis.io/commands/type&gt;)</p> <h2>STRINGS</h2> <h3>append</h3>
<pre>  $r-&gt;append(key, value)
</pre>
<p>Append a value to a key (see &lt;https://redis.io/commands/append&gt;)</p> <h3>bitcount</h3>
<pre>  $r-&gt;bitcount(key, [start end])
</pre>
<p>Count set bits in a string (see &lt;https://redis.io/commands/bitcount&gt;)</p> <h3>bitop</h3>
<pre>  $r-&gt;bitop(operation, destkey, key [key ...])
</pre>
<p>Perform bitwise operations between strings (see &lt;https://redis.io/commands/bitop&gt;)</p> <h3>bitpos</h3>
<pre>  $r-&gt;bitpos(key, bit, [start], [end])
</pre>
<p>Find first bit set or clear in a string (see &lt;https://redis.io/commands/bitpos&gt;)</p> <h3>blpop</h3>
<pre>  $r-&gt;blpop(key [key ...], timeout)
</pre>
<p>Remove and get the first element in a list, or block until one is available (see &lt;https://redis.io/commands/blpop&gt;)</p> <h3>brpop</h3>
<pre>  $r-&gt;brpop(key [key ...], timeout)
</pre>
<p>Remove and get the last element in a list, or block until one is available (see &lt;https://redis.io/commands/brpop&gt;)</p> <h3>brpoplpush</h3>
<pre>  $r-&gt;brpoplpush(source, destination, timeout)
</pre>
<p>Pop a value from a list, push it to another list and return it; or block until one is available (see &lt;https://redis.io/commands/brpoplpush&gt;)</p> <h3>decr</h3>
<pre>  $r-&gt;decr(key)
</pre>
<p>Decrement the integer value of a key by one (see &lt;https://redis.io/commands/decr&gt;)</p> <h3>decrby</h3>
<pre>  $r-&gt;decrby(key, decrement)
</pre>
<p>Decrement the integer value of a key by the given number (see &lt;https://redis.io/commands/decrby&gt;)</p> <h3>get</h3>
<pre>  $r-&gt;get(key)
</pre>
<p>Get the value of a key (see &lt;https://redis.io/commands/get&gt;)</p> <h3>getbit</h3>
<pre>  $r-&gt;getbit(key, offset)
</pre>
<p>Returns the bit value at offset in the string value stored at key (see &lt;https://redis.io/commands/getbit&gt;)</p> <h3>getrange</h3>
<pre>  $r-&gt;getrange(key, start, end)
</pre>
<p>Get a substring of the string stored at a key (see &lt;https://redis.io/commands/getrange&gt;)</p> <h3>getset</h3>
<pre>  $r-&gt;getset(key, value)
</pre>
<p>Set the string value of a key and return its old value (see &lt;https://redis.io/commands/getset&gt;)</p> <h3>incr</h3>
<pre>  $r-&gt;incr(key)
</pre>
<p>Increment the integer value of a key by one (see &lt;https://redis.io/commands/incr&gt;)</p> <h3>incrby</h3>
<pre>  $r-&gt;incrby(key, increment)
</pre>
<p>Increment the integer value of a key by the given amount (see &lt;https://redis.io/commands/incrby&gt;)</p> <h3>incrbyfloat</h3>
<pre>  $r-&gt;incrbyfloat(key, increment)
</pre>
<p>Increment the float value of a key by the given amount (see &lt;https://redis.io/commands/incrbyfloat&gt;)</p> <h3>mget</h3>
<pre>  $r-&gt;mget(key [key ...])
</pre>
<p>Get the values of all the given keys (see &lt;https://redis.io/commands/mget&gt;)</p> <h3>mset</h3>
<pre>  $r-&gt;mset(key value [key value ...])
</pre>
<p>Set multiple keys to multiple values (see &lt;https://redis.io/commands/mset&gt;)</p> <h3>msetnx</h3>
<pre>  $r-&gt;msetnx(key value [key value ...])
</pre>
<p>Set multiple keys to multiple values, only if none of the keys exist (see &lt;https://redis.io/commands/msetnx&gt;)</p> <h3>psetex</h3>
<pre>  $r-&gt;psetex(key, milliseconds, value)
</pre>
<p>Set the value and expiration in milliseconds of a key (see &lt;https://redis.io/commands/psetex&gt;)</p> <h3>set</h3>
<pre>  $r-&gt;set(key, value, ['EX',  seconds], ['PX', milliseconds], ['NX'|'XX'])
</pre>
<p>Set the string value of a key (see &lt;https://redis.io/commands/set&gt;). Example:</p>

<pre>  $r-&gt;set('key', 'test', 'EX', 60, 'NX')
</pre> <h3>setbit</h3>
<pre>  $r-&gt;setbit(key, offset, value)
</pre>
<p>Sets or clears the bit at offset in the string value stored at key (see &lt;https://redis.io/commands/setbit&gt;)</p> <h3>setex</h3>
<pre>  $r-&gt;setex(key, seconds, value)
</pre>
<p>Set the value and expiration of a key (see &lt;https://redis.io/commands/setex&gt;)</p> <h3>setnx</h3>
<pre>  $r-&gt;setnx(key, value)
</pre>
<p>Set the value of a key, only if the key does not exist (see &lt;https://redis.io/commands/setnx&gt;)</p> <h3>setrange</h3>
<pre>  $r-&gt;setrange(key, offset, value)
</pre>
<p>Overwrite part of a string at key starting at the specified offset (see &lt;https://redis.io/commands/setrange&gt;)</p> <h3>strlen</h3>
<pre>  $r-&gt;strlen(key)
</pre>
<p>Get the length of the value stored in a key (see &lt;https://redis.io/commands/strlen&gt;)</p> <h2>HASHES</h2> <h3>hdel</h3>
<pre>  $r-&gt;hdel(key, field [field ...])
</pre>
<p>Delete one or more hash fields (see &lt;https://redis.io/commands/hdel&gt;)</p> <h3>hexists</h3>
<pre>  $r-&gt;hexists(key, field)
</pre>
<p>Determine if a hash field exists (see &lt;https://redis.io/commands/hexists&gt;)</p> <h3>hget</h3>
<pre>  $r-&gt;hget(key, field)
</pre>
<p>Get the value of a hash field (see &lt;https://redis.io/commands/hget&gt;)</p> <h3>hgetall</h3>
<pre>  $r-&gt;hgetall(key)
</pre>
<p>Get all the fields and values in a hash (see &lt;https://redis.io/commands/hgetall&gt;)</p> <h3>hincrby</h3>
<pre>  $r-&gt;hincrby(key, field, increment)
</pre>
<p>Increment the integer value of a hash field by the given number (see &lt;https://redis.io/commands/hincrby&gt;)</p> <h3>hincrbyfloat</h3>
<pre>  $r-&gt;hincrbyfloat(key, field, increment)
</pre>
<p>Increment the float value of a hash field by the given amount (see &lt;https://redis.io/commands/hincrbyfloat&gt;)</p> <h3>hkeys</h3>
<pre>  $r-&gt;hkeys(key)
</pre>
<p>Get all the fields in a hash (see &lt;https://redis.io/commands/hkeys&gt;)</p> <h3>hlen</h3>
<pre>  $r-&gt;hlen(key)
</pre>
<p>Get the number of fields in a hash (see &lt;https://redis.io/commands/hlen&gt;)</p> <h3>hmget</h3>
<pre>  $r-&gt;hmget(key, field [field ...])
</pre>
<p>Get the values of all the given hash fields (see &lt;https://redis.io/commands/hmget&gt;)</p> <h3>hmset</h3>
<pre>  $r-&gt;hmset(key, field value [field value ...])
</pre>
<p>Set multiple hash fields to multiple values (see &lt;https://redis.io/commands/hmset&gt;)</p> <h3>hscan</h3>
<pre>  $r-&gt;hscan(key, cursor, [MATCH pattern], [COUNT count])
</pre>
<p>Incrementally iterate hash fields and associated values (see &lt;https://redis.io/commands/hscan&gt;)</p> <h3>hset</h3>
<pre>  $r-&gt;hset(key, field, value)
</pre>
<p>Set the string value of a hash field (see &lt;https://redis.io/commands/hset&gt;)</p> <h3>hsetnx</h3>
<pre>  $r-&gt;hsetnx(key, field, value)
</pre>
<p>Set the value of a hash field, only if the field does not exist (see &lt;https://redis.io/commands/hsetnx&gt;)</p> <h3>hvals</h3>
<pre>  $r-&gt;hvals(key)
</pre>
<p>Get all the values in a hash (see &lt;https://redis.io/commands/hvals&gt;)</p> <h2>SETS</h2> <h3>sadd</h3>
<pre>  $r-&gt;sadd(key, member [member ...])
</pre>
<p>Add one or more members to a set (see &lt;https://redis.io/commands/sadd&gt;)</p> <h3>scard</h3>
<pre>  $r-&gt;scard(key)
</pre>
<p>Get the number of members in a set (see &lt;https://redis.io/commands/scard&gt;)</p> <h3>sdiff</h3>
<pre>  $r-&gt;sdiff(key [key ...])
</pre>
<p>Subtract multiple sets (see &lt;https://redis.io/commands/sdiff&gt;)</p> <h3>sdiffstore</h3>
<pre>  $r-&gt;sdiffstore(destination, key [key ...])
</pre>
<p>Subtract multiple sets and store the resulting set in a key (see &lt;https://redis.io/commands/sdiffstore&gt;)</p> <h3>sinter</h3>
<pre>  $r-&gt;sinter(key [key ...])
</pre>
<p>Intersect multiple sets (see &lt;https://redis.io/commands/sinter&gt;)</p> <h3>sinterstore</h3>
<pre>  $r-&gt;sinterstore(destination, key [key ...])
</pre>
<p>Intersect multiple sets and store the resulting set in a key (see &lt;https://redis.io/commands/sinterstore&gt;)</p> <h3>sismember</h3>
<pre>  $r-&gt;sismember(key, member)
</pre>
<p>Determine if a given value is a member of a set (see &lt;https://redis.io/commands/sismember&gt;)</p> <h3>smembers</h3>
<pre>  $r-&gt;smembers(key)
</pre>
<p>Get all the members in a set (see &lt;https://redis.io/commands/smembers&gt;)</p> <h3>smove</h3>
<pre>  $r-&gt;smove(source, destination, member)
</pre>
<p>Move a member from one set to another (see &lt;https://redis.io/commands/smove&gt;)</p> <h3>spop</h3>
<pre>  $r-&gt;spop(key)
</pre>
<p>Remove and return a random member from a set (see &lt;https://redis.io/commands/spop&gt;)</p> <h3>srandmember</h3>
<pre>  $r-&gt;srandmember(key, [count])
</pre>
<p>Get one or multiple random members from a set (see &lt;https://redis.io/commands/srandmember&gt;)</p> <h3>srem</h3>
<pre>  $r-&gt;srem(key, member [member ...])
</pre>
<p>Remove one or more members from a set (see &lt;https://redis.io/commands/srem&gt;)</p> <h3>sscan</h3>
<pre>  $r-&gt;sscan(key, cursor, [MATCH pattern], [COUNT count])
</pre>
<p>Incrementally iterate Set elements (see &lt;https://redis.io/commands/sscan&gt;)</p> <h3>sunion</h3>
<pre>  $r-&gt;sunion(key [key ...])
</pre>
<p>Add multiple sets (see &lt;https://redis.io/commands/sunion&gt;)</p> <h3>sunionstore</h3>
<pre>  $r-&gt;sunionstore(destination, key [key ...])
</pre>
<p>Add multiple sets and store the resulting set in a key (see &lt;https://redis.io/commands/sunionstore&gt;)</p> <h2>SORTED SETS</h2> <h3>zadd</h3>
<pre>  $r-&gt;zadd(key, score member [score member ...])
</pre>
<p>Add one or more members to a sorted set, or update its score if it already exists (see &lt;https://redis.io/commands/zadd&gt;)</p> <h3>zcard</h3>
<pre>  $r-&gt;zcard(key)
</pre>
<p>Get the number of members in a sorted set (see &lt;https://redis.io/commands/zcard&gt;)</p> <h3>zcount</h3>
<pre>  $r-&gt;zcount(key, min, max)
</pre>
<p>Count the members in a sorted set with scores within the given values (see &lt;https://redis.io/commands/zcount&gt;)</p> <h3>zincrby</h3>
<pre>  $r-&gt;zincrby(key, increment, member)
</pre>
<p>Increment the score of a member in a sorted set (see &lt;https://redis.io/commands/zincrby&gt;)</p> <h3>zinterstore</h3>
<pre>  $r-&gt;zinterstore(destination, numkeys, key [key ...], [WEIGHTS weight [weight ...]], [AGGREGATE SUM|MIN|MAX])
</pre>
<p>Intersect multiple sorted sets and store the resulting sorted set in a new key (see &lt;https://redis.io/commands/zinterstore&gt;)</p> <h3>zlexcount</h3>
<pre>  $r-&gt;zlexcount(key, min, max)
</pre>
<p>Count the number of members in a sorted set between a given lexicographical range (see &lt;https://redis.io/commands/zlexcount&gt;)</p> <h3>zrange</h3>
<pre>  $r-&gt;zrange(key, start, stop, [WITHSCORES])
</pre>
<p>Return a range of members in a sorted set, by index (see &lt;https://redis.io/commands/zrange&gt;)</p> <h3>zrangebylex</h3>
<pre>  $r-&gt;zrangebylex(key, min, max, [LIMIT offset count])
</pre>
<p>Return a range of members in a sorted set, by lexicographical range (see &lt;https://redis.io/commands/zrangebylex&gt;)</p> <h3>zrangebyscore</h3>
<pre>  $r-&gt;zrangebyscore(key, min, max, [WITHSCORES], [LIMIT offset count])
</pre>
<p>Return a range of members in a sorted set, by score (see &lt;https://redis.io/commands/zrangebyscore&gt;)</p> <h3>zrank</h3>
<pre>  $r-&gt;zrank(key, member)
</pre>
<p>Determine the index of a member in a sorted set (see &lt;https://redis.io/commands/zrank&gt;)</p> <h3>zrem</h3>
<pre>  $r-&gt;zrem(key, member [member ...])
</pre>
<p>Remove one or more members from a sorted set (see &lt;https://redis.io/commands/zrem&gt;)</p> <h3>zremrangebylex</h3>
<pre>  $r-&gt;zremrangebylex(key, min, max)
</pre>
<p>Remove all members in a sorted set between the given lexicographical range (see &lt;https://redis.io/commands/zremrangebylex&gt;)</p> <h3>zremrangebyrank</h3>
<pre>  $r-&gt;zremrangebyrank(key, start, stop)
</pre>
<p>Remove all members in a sorted set within the given indexes (see &lt;https://redis.io/commands/zremrangebyrank&gt;)</p> <h3>zremrangebyscore</h3>
<pre>  $r-&gt;zremrangebyscore(key, min, max)
</pre>
<p>Remove all members in a sorted set within the given scores (see &lt;https://redis.io/commands/zremrangebyscore&gt;)</p> <h3>zrevrange</h3>
<pre>  $r-&gt;zrevrange(key, start, stop, [WITHSCORES])
</pre>
<p>Return a range of members in a sorted set, by index, with scores ordered from high to low (see &lt;https://redis.io/commands/zrevrange&gt;)</p> <h3>zrevrangebylex</h3>
<pre>  $r-&gt;zrevrangebylex(key, max, min, [LIMIT offset count])
</pre>
<p>Return a range of members in a sorted set, by lexicographical range, ordered from higher to lower strings. (see &lt;https://redis.io/commands/zrevrangebylex&gt;)</p> <h3>zrevrangebyscore</h3>
<pre>  $r-&gt;zrevrangebyscore(key, max, min, [WITHSCORES], [LIMIT offset count])
</pre>
<p>Return a range of members in a sorted set, by score, with scores ordered from high to low (see &lt;https://redis.io/commands/zrevrangebyscore&gt;)</p> <h3>zrevrank</h3>
<pre>  $r-&gt;zrevrank(key, member)
</pre>
<p>Determine the index of a member in a sorted set, with scores ordered from high to low (see &lt;https://redis.io/commands/zrevrank&gt;)</p> <h3>zscan</h3>
<pre>  $r-&gt;zscan(key, cursor, [MATCH pattern], [COUNT count])
</pre>
<p>Incrementally iterate sorted sets elements and associated scores (see &lt;https://redis.io/commands/zscan&gt;)</p> <h3>zscore</h3>
<pre>  $r-&gt;zscore(key, member)
</pre>
<p>Get the score associated with the given member in a sorted set (see &lt;https://redis.io/commands/zscore&gt;)</p> <h3>zunionstore</h3>
<pre>  $r-&gt;zunionstore(destination, numkeys, key [key ...], [WEIGHTS weight [weight ...]], [AGGREGATE SUM|MIN|MAX])
</pre>
<p>Add multiple sorted sets and store the resulting sorted set in a new key (see &lt;https://redis.io/commands/zunionstore&gt;)</p> <h2>HYPERLOGLOG</h2> <h3>pfadd</h3>
<pre>  $r-&gt;pfadd(key, element [element ...])
</pre>
<p>Adds the specified elements to the specified HyperLogLog. (see &lt;https://redis.io/commands/pfadd&gt;)</p> <h3>pfcount</h3>
<pre>  $r-&gt;pfcount(key [key ...])
</pre>
<p>Return the approximated cardinality of the set(s) observed by the HyperLogLog at key(s). (see &lt;https://redis.io/commands/pfcount&gt;)</p> <h3>pfmerge</h3>
<pre>  $r-&gt;pfmerge(destkey, sourcekey [sourcekey ...])
</pre>
<p>Merge N different HyperLogLogs into a single one. (see &lt;https://redis.io/commands/pfmerge&gt;)</p> <h2>PUB/SUB</h2> <h3>pubsub</h3>
<pre>  $r-&gt;pubsub(subcommand, [argument [argument ...]])
</pre>
<p>Inspect the state of the Pub/Sub subsystem (see &lt;https://redis.io/commands/pubsub&gt;)</p> <h2>TRANSACTIONS</h2> <h3>discard</h3>
<pre>  $r-&gt;discard()
</pre>
<p>Discard all commands issued after MULTI (see &lt;https://redis.io/commands/discard&gt;)</p> <h3>exec</h3>
<pre>  $r-&gt;exec()
</pre>
<p>Execute all commands issued after MULTI (see &lt;https://redis.io/commands/exec&gt;)</p> <h3>multi</h3>
<pre>  $r-&gt;multi()
</pre>
<p>Mark the start of a transaction block (see &lt;https://redis.io/commands/multi&gt;)</p> <h3>unwatch</h3>
<pre>  $r-&gt;unwatch()
</pre>
<p>Forget about all watched keys (see &lt;https://redis.io/commands/unwatch&gt;)</p> <h3>watch</h3>
<pre>  $r-&gt;watch(key [key ...])
</pre>
<p>Watch the given keys to determine execution of the MULTI/EXEC block (see &lt;https://redis.io/commands/watch&gt;)</p> <h2>SCRIPTING</h2> <h3>eval</h3>
<pre>  $r-&gt;eval(script, numkeys, key [key ...], arg [arg ...])
</pre>
<p>Execute a Lua script server side (see &lt;https://redis.io/commands/eval&gt;)</p> <h3>evalsha</h3>
<pre>  $r-&gt;evalsha(sha1, numkeys, key [key ...], arg [arg ...])
</pre>
<p>Execute a Lua script server side (see &lt;https://redis.io/commands/evalsha&gt;)</p> <h3>script_exists</h3>
<pre>  $r-&gt;script_exists(script [script ...])
</pre>
<p>Check existence of scripts in the script cache. (see &lt;https://redis.io/commands/script-exists&gt;)</p> <h3>script_flush</h3>
<pre>  $r-&gt;script_flush()
</pre>
<p>Remove all the scripts from the script cache. (see &lt;https://redis.io/commands/script-flush&gt;)</p> <h3>script_kill</h3>
<pre>  $r-&gt;script_kill()
</pre>
<p>Kill the script currently in execution. (see &lt;https://redis.io/commands/script-kill&gt;)</p> <h3>script_load</h3>
<pre>  $r-&gt;script_load(script)
</pre>
<p>Load the specified Lua script into the script cache. (see &lt;https://redis.io/commands/script-load&gt;)</p> <h2>CONNECTION</h2> <h3>auth</h3>
<pre>  $r-&gt;auth(password)
</pre>
<p>Authenticate to the server (see &lt;https://redis.io/commands/auth&gt;)</p>

<pre>  $r-&gt;auth(username, password)
</pre>
<p>Authenticate to the server using Redis 6.0+ ACL System (see &lt;https://redis.io/commands/auth&gt;)</p> <h3>echo</h3>
<pre>  $r-&gt;echo(message)
</pre>
<p>Echo the given string (see &lt;https://redis.io/commands/echo&gt;)</p> <h3>ping</h3>
<pre>  $r-&gt;ping()
</pre>
<p>Ping the server (see &lt;https://redis.io/commands/ping&gt;)</p> <h3>quit</h3>
<pre>  $r-&gt;quit()
</pre>
<p>Close the connection (see &lt;https://redis.io/commands/quit&gt;)</p> <h3>select</h3>
<pre>  $r-&gt;select(index)
</pre>
<p>Change the selected database for the current connection (see &lt;https://redis.io/commands/select&gt;)</p> <h2>SERVER</h2> <h3>bgrewriteaof</h3>
<pre>  $r-&gt;bgrewriteaof()
</pre>
<p>Asynchronously rewrite the append-only file (see &lt;https://redis.io/commands/bgrewriteaof&gt;)</p> <h3>bgsave</h3>
<pre>  $r-&gt;bgsave()
</pre>
<p>Asynchronously save the dataset to disk (see &lt;https://redis.io/commands/bgsave&gt;)</p> <h3>client_getname</h3>
<pre>  $r-&gt;client_getname()
</pre>
<p>Get the current connection name (see &lt;https://redis.io/commands/client-getname&gt;)</p> <h3>client_kill</h3>
<pre>  $r-&gt;client_kill([ip:port], [ID client-id], [TYPE normal|slave|pubsub], [ADDR ip:port], [SKIPME yes/no])
</pre>
<p>Kill the connection of a client (see &lt;https://redis.io/commands/client-kill&gt;)</p> <h3>client_list</h3>
<pre>  $r-&gt;client_list()
</pre>
<p>Get the list of client connections (see &lt;https://redis.io/commands/client-list&gt;)</p> <h3>client_pause</h3>
<pre>  $r-&gt;client_pause(timeout)
</pre>
<p>Stop processing commands from clients for some time (see &lt;https://redis.io/commands/client-pause&gt;)</p> <h3>client_setname</h3>
<pre>  $r-&gt;client_setname(connection-name)
</pre>
<p>Set the current connection name (see &lt;https://redis.io/commands/client-setname&gt;)</p> <h3>cluster_slots</h3>
<pre>  $r-&gt;cluster_slots()
</pre>
<p>Get array of Cluster slot to node mappings (see &lt;https://redis.io/commands/cluster-slots&gt;)</p> <h3>command</h3>
<pre>  $r-&gt;command()
</pre>
<p>Get array of Redis command details (see &lt;https://redis.io/commands/command&gt;)</p> <h3>command_count</h3>
<pre>  $r-&gt;command_count()
</pre>
<p>Get total number of Redis commands (see &lt;https://redis.io/commands/command-count&gt;)</p> <h3>command_getkeys</h3>
<pre>  $r-&gt;command_getkeys()
</pre>
<p>Extract keys given a full Redis command (see &lt;https://redis.io/commands/command-getkeys&gt;)</p> <h3>command_info</h3>
<pre>  $r-&gt;command_info(command-name [command-name ...])
</pre>
<p>Get array of specific Redis command details (see &lt;https://redis.io/commands/command-info&gt;)</p> <h3>config_get</h3>
<pre>  $r-&gt;config_get(parameter)
</pre>
<p>Get the value of a configuration parameter (see &lt;https://redis.io/commands/config-get&gt;)</p> <h3>config_resetstat</h3>
<pre>  $r-&gt;config_resetstat()
</pre>
<p>Reset the stats returned by INFO (see &lt;https://redis.io/commands/config-resetstat&gt;)</p> <h3>config_rewrite</h3>
<pre>  $r-&gt;config_rewrite()
</pre>
<p>Rewrite the configuration file with the in memory configuration (see &lt;https://redis.io/commands/config-rewrite&gt;)</p> <h3>config_set</h3>
<pre>  $r-&gt;config_set(parameter, value)
</pre>
<p>Set a configuration parameter to the given value (see &lt;https://redis.io/commands/config-set&gt;)</p> <h3>dbsize</h3>
<pre>  $r-&gt;dbsize()
</pre>
<p>Return the number of keys in the selected database (see &lt;https://redis.io/commands/dbsize&gt;)</p> <h3>debug_object</h3>
<pre>  $r-&gt;debug_object(key)
</pre>
<p>Get debugging information about a key (see &lt;https://redis.io/commands/debug-object&gt;)</p> <h3>debug_segfault</h3>
<pre>  $r-&gt;debug_segfault()
</pre>
<p>Make the server crash (see &lt;https://redis.io/commands/debug-segfault&gt;)</p> <h3>flushall</h3>
<pre>  $r-&gt;flushall()
</pre>
<p>Remove all keys from all databases (see &lt;https://redis.io/commands/flushall&gt;)</p> <h3>flushdb</h3>
<pre>  $r-&gt;flushdb()
</pre>
<p>Remove all keys from the current database (see &lt;https://redis.io/commands/flushdb&gt;)</p> <h3>info</h3>
<pre>  $r-&gt;info([section])
</pre>
<p>Get information and statistics about the server (see &lt;https://redis.io/commands/info&gt;)</p> <h3>lastsave</h3>
<pre>  $r-&gt;lastsave()
</pre>
<p>Get the UNIX time stamp of the last successful save to disk (see &lt;https://redis.io/commands/lastsave&gt;)</p> <h3>lindex</h3>
<pre>  $r-&gt;lindex(key, index)
</pre>
<p>Get an element from a list by its index (see &lt;https://redis.io/commands/lindex&gt;)</p> <h3>linsert</h3>
<pre>  $r-&gt;linsert(key, BEFORE|AFTER, pivot, value)
</pre>
<p>Insert an element before or after another element in a list (see &lt;https://redis.io/commands/linsert&gt;)</p> <h3>llen</h3>
<pre>  $r-&gt;llen(key)
</pre>
<p>Get the length of a list (see &lt;https://redis.io/commands/llen&gt;)</p> <h3>lpop</h3>
<pre>  $r-&gt;lpop(key)
</pre>
<p>Remove and get the first element in a list (see &lt;https://redis.io/commands/lpop&gt;)</p> <h3>lpush</h3>
<pre>  $r-&gt;lpush(key, value [value ...])
</pre>
<p>Prepend one or multiple values to a list (see &lt;https://redis.io/commands/lpush&gt;)</p> <h3>lpushx</h3>
<pre>  $r-&gt;lpushx(key, value)
</pre>
<p>Prepend a value to a list, only if the list exists (see &lt;https://redis.io/commands/lpushx&gt;)</p> <h3>lrange</h3>
<pre>  $r-&gt;lrange(key, start, stop)
</pre>
<p>Get a range of elements from a list (see &lt;https://redis.io/commands/lrange&gt;)</p> <h3>lrem</h3>
<pre>  $r-&gt;lrem(key, count, value)
</pre>
<p>Remove elements from a list (see &lt;https://redis.io/commands/lrem&gt;)</p> <h3>lset</h3>
<pre>  $r-&gt;lset(key, index, value)
</pre>
<p>Set the value of an element in a list by its index (see &lt;https://redis.io/commands/lset&gt;)</p> <h3>ltrim</h3>
<pre>  $r-&gt;ltrim(key, start, stop)
</pre>
<p>Trim a list to the specified range (see &lt;https://redis.io/commands/ltrim&gt;)</p> <h3>monitor</h3>
<pre>  $r-&gt;monitor()
</pre>
<p>Listen for all requests received by the server in real time (see &lt;https://redis.io/commands/monitor&gt;)</p> <h3>role</h3>
<pre>  $r-&gt;role()
</pre>
<p>Return the role of the instance in the context of replication (see &lt;https://redis.io/commands/role&gt;)</p> <h3>rpop</h3>
<pre>  $r-&gt;rpop(key)
</pre>
<p>Remove and get the last element in a list (see &lt;https://redis.io/commands/rpop&gt;)</p> <h3>rpoplpush</h3>
<pre>  $r-&gt;rpoplpush(source, destination)
</pre>
<p>Remove the last element in a list, append it to another list and return it (see &lt;https://redis.io/commands/rpoplpush&gt;)</p> <h3>rpush</h3>
<pre>  $r-&gt;rpush(key, value [value ...])
</pre>
<p>Append one or multiple values to a list (see &lt;https://redis.io/commands/rpush&gt;)</p> <h3>rpushx</h3>
<pre>  $r-&gt;rpushx(key, value)
</pre>
<p>Append a value to a list, only if the list exists (see &lt;https://redis.io/commands/rpushx&gt;)</p> <h3>save</h3>
<pre>  $r-&gt;save()
</pre>
<p>Synchronously save the dataset to disk (see &lt;https://redis.io/commands/save&gt;)</p> <h3>shutdown</h3>
<pre>  $r-&gt;shutdown([NOSAVE], [SAVE])
</pre>
<p>Synchronously save the dataset to disk and then shut down the server (see &lt;https://redis.io/commands/shutdown&gt;)</p> <h3>slaveof</h3>
<pre>  $r-&gt;slaveof(host, port)
</pre>
<p>Make the server a slave of another instance, or promote it as master (see &lt;https://redis.io/commands/slaveof&gt;)</p> <h3>slowlog</h3>
<pre>  $r-&gt;slowlog(subcommand, [argument])
</pre>
<p>Manages the Redis slow queries log (see &lt;https://redis.io/commands/slowlog&gt;)</p> <h3>sync</h3>
<pre>  $r-&gt;sync()
</pre>
<p>Internal command used for replication (see &lt;https://redis.io/commands/sync&gt;)</p> <h3>time</h3>
<pre>  $r-&gt;time()
</pre>
<p>Return the current server time (see &lt;https://redis.io/commands/time&gt;)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The following persons contributed to this project (random order):</p>
<ul> <li>Aaron Crane (pipelining and AUTOLOAD caching support)</li> <li>Dirk Vleugels</li> <li>Flavio Poletti</li> <li>Jeremy Zawodny</li> <li>sunnavy at bestpractical.com</li> <li>Thiago Berlitz Rondon</li> <li>Ulrich Habel</li> <li>Ivan Kruglov</li> <li>Steffen Mueller &lt;smueller@cpan.org&gt;</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Pedro Melo &lt;melo@cpan.org&gt;</li> <li>Damien Krotkine &lt;dams@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Pedro Melo, Damien Krotkine.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
