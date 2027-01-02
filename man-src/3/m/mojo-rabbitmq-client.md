---
title: "Mojo::RabbitMQ::Client(3)"
name: "mojo-rabbitmq-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-rabbitmq-client/"
description: "Mojo::RabbitMQ::Client – Mojo::IOLoop based RabbitMQ client"
---

<p>Mojo::RabbitMQ::Client – Mojo::IOLoop based RabbitMQ client</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::RabbitMQ::Client;
  # Supply URL according to (https://www.rabbitmq.com/uri-spec.html)
  my $client = Mojo::RabbitMQ::Client-&gt;new(
    url =&gt; 'amqp://guest:guest@127.0.0.1:5672/');
  # Catch all client related errors
  $client-&gt;catch(sub { warn "Some error caught in client"; });
  # When connection is in Open state, open new channel
  $client-&gt;on(
    open =&gt; sub {
      my ($client) = @_;
      # Create a new channel with auto-assigned id
      my $channel = Mojo::RabbitMQ::Client::Channel-&gt;new();
      $channel-&gt;catch(sub { warn "Error on channel received"; });
      $channel-&gt;on(
        open =&gt; sub {
          my ($channel) = @_;
          $channel-&gt;qos(prefetch_count =&gt; 1)-&gt;deliver;
          # Publish some example message to test_queue
          my $publish = $channel-&gt;publish(
            exchange    =&gt; 'test',
            routing_key =&gt; 'test_queue',
            body        =&gt; 'Test message',
            mandatory   =&gt; 0,
            immediate   =&gt; 0,
            header      =&gt; {}
          );
          # Deliver this message to server
          $publish-&gt;deliver;
          # Start consuming messages from test_queue
          my $consumer = $channel-&gt;consume(queue =&gt; 'test_queue');
          $consumer-&gt;on(message =&gt; sub { say "Got a message" });
          $consumer-&gt;deliver;
        }
      );
      $channel-&gt;on(close =&gt; sub { $log-&gt;error('Channel closed') });
      $client-&gt;open_channel($channel);
    }
  );
  # Start connection
  $client-&gt;connect();
  # Start Mojo::IOLoop if not running already
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;</code></pre><h3>CONSUMER</h3><pre><code>  use Mojo::RabbitMQ::Client;
  my $consumer = Mojo::RabbitMQ::Client-&gt;consumer(
    url      =&gt; 'amqp://guest:guest@127.0.0.1:5672/?exchange=mojo&amp;queue=mojo',
    defaults =&gt; {
      qos      =&gt; {prefetch_count =&gt; 1},
      queue    =&gt; {durable        =&gt; 1},
      consumer =&gt; {no_ack         =&gt; 0},
    }
  );
  $consumer-&gt;catch(sub { die "Some error caught in Consumer" } );
  $consumer-&gt;on('success' =&gt; sub { say "Consumer ready" });
  $consumer-&gt;on(
    'message' =&gt; sub {
      my ($consumer, $message) = @_;
      $consumer-&gt;channel-&gt;ack($message)-&gt;deliver;
    }
  );
  $consumer-&gt;start();
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;</code></pre><h3>PUBLISHER</h3><pre><code>  use Mojo::RabbitMQ::Client;
  my $publisher = Mojo::RabbitMQ::Client-&gt;publisher(
    url =&gt; 'amqp://guest:guest@127.0.0.1:5672/?exchange=mojo&amp;routing_key=mojo'
  );
  $publisher-&gt;publish('plain text');
  $publisher-&gt;publish(
    {encode =&gt; { to =&gt; 'json'}},
    routing_key =&gt; 'mojo_mq'
  )-&gt;then(sub {
    say "Message published";
  })-&gt;catch(sub {
    die "Publishing failed"
  })-&gt;wait;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::RabbitMQ::Client is a rewrite of AnyEvent::RabbitMQ to work on top of Mojo::IOLoop.</p> <h2>EVENTS</h2>
<p>Mojo::RabbitMQ::Client inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>connect</h3>
<pre>  $client-&gt;on(connect =&gt; sub {
    my ($client, $stream) = @_;
    ...
  });
</pre>
<p>Emitted when TCP/IP connection with RabbitMQ server is established.</p> <h3>open</h3>
<pre>  $client-&gt;on(open =&gt; sub {
    my ($client) = @_;
    ...
  });
</pre>
<p>Emitted AMQP protocol Connection.Open-Ok method is received.</p> <h3>close</h3>
<pre>  $client-&gt;on(close =&gt; sub {
    my ($client) = @_;
    ...
  });
</pre>
<p>Emitted on reception of Connection.Close-Ok method.</p> <h3>disconnect</h3>
<pre>  $client-&gt;on(close =&gt; sub {
    my ($client) = @_;
    ...
  });
</pre>
<p>Emitted when TCP/IP connection gets disconnected.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::RabbitMQ::Client has following attributes.</p> <h3>tls</h3>
<pre>  my $tls = $client-&gt;tls;
  $client = $client-&gt;tls(1)
</pre>
<p>Force secure connection. Default is disabled (0).</p> <h3>user</h3>
<pre>  my $user = $client-&gt;user;
  $client  = $client-&gt;user('guest')
</pre>
<p>Sets username for authorization, by default it's not defined.</p> <h3>pass</h3>
<pre>  my $pass = $client-&gt;pass;
  $client  = $client-&gt;pass('secret')
</pre>
<p>Sets user password for authorization, by default it's not defined.</p> <h3>host</h3>
<pre>  my $host = $client-&gt;host;
  $client  = $client-&gt;host('localhost')
</pre>
<p>Hostname or IP address of RabbitMQ server. Defaults to &quot;localhost&quot;.</p> <h3>port</h3>
<pre>  my $port = $client-&gt;port;
  $client  = $client-&gt;port(1234)
</pre>
<p>Port on which RabbitMQ server listens for new connections. Defaults to 5672, which is standard RabbitMQ server listen port.</p> <h3>vhost</h3>
<pre>  my $vhost = $client-&gt;vhost;
  $client  = $client-&gt;vhost('/')
</pre>
<p>RabbitMQ virtual server to user. Default is &quot;/&quot;.</p> <h3>params</h3>
<pre>  my $params = $client-&gt;params;
  $client  = $client-&gt;params(Mojo::Parameters-&gt;new('verify=1'))
</pre>
<p>Sets additional parameters for connection. Default is not defined.</p>
<p>For list of supported parameters see &quot;SUPPORTED QUERY PARAMETERS&quot;.</p> <h3>url</h3>
<pre>  my $url = $client-&gt;url;
  $client = $client-&gt;url('amqp://...');
</pre>
<p>Sets all connection parameters in one string, according to specification from &lt;https://www.rabbitmq.com/uri-spec.html&gt;.</p>

<pre>  amqp_URI       = &quot;amqp[s]://&quot; amqp_authority [ &quot;/&quot; vhost ] [ &quot;?&quot; query ]
  amqp_authority = [ amqp_userinfo &quot;@&quot; ] host [ &quot;:&quot; port ]
  amqp_userinfo  = username [ &quot;:&quot; password ]
  username       = *( unreserved / pct-encoded / sub-delims )
  password       = *( unreserved / pct-encoded / sub-delims )
  vhost          = segment
</pre> <h3>heartbeat_timeout</h3>
<pre>  my $timeout = $client-&gt;heartbeat_timeout;
  $client     = $client-&gt;heartbeat_timeout(180);
</pre>
<p>Heartbeats are use to monitor peer reachability in AMQP. Default value is 60 seconds, if set to 0 no heartbeats will be sent.</p> <h3>connect_timeout</h3>
<pre>  my $timeout = $client-&gt;connect_timeout;
  $client     = $client-&gt;connect_timeout(5);
</pre>
<p>Connection timeout used by Mojo::IOLoop::Client. Defaults to environment variable &quot;MOJO_CONNECT_TIMEOUT&quot; or 10 seconds if nothing else is set.</p> <h3>max_channels</h3>
<pre>  my $max_channels = $client-&gt;max_channels;
  $client          = $client-&gt;max_channels(10);
</pre>
<p>Maximum number of channels allowed to be active. Defaults to 0 which means no implicit limit.</p>
<p>When you try to call &quot;add_channel&quot; over limit an &quot;error&quot; will be emitted on channel saying that: <i>Maximum number of channels reached</i>.</p> <h2>STATIC METHODS</h2> <h3>consumer</h3>
<pre>  my $client = Mojo::RabbitMQ::Client-&gt;consumer(...)
</pre>
<p>Shortcut for creating Mojo::RabbitMQ::Client::Consumer.</p> <h3>publisher</h3>
<pre>  my $client = Mojo::RabbitMQ::Client-&gt;publisher(...)
</pre>
<p>Shortcut for creating Mojo::RabbitMQ::Client::Publisher.</p> <h2>METHODS</h2>
<p>Mojo::RabbitMQ::Client inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>connect</h3>
<pre>  $client-&gt;connect();
</pre>
<p>Tries to connect to RabbitMQ server and negotiate AMQP protocol.</p> <h3>close</h3>
<pre>  $client-&gt;close();
</pre> <h3>param</h3>
<pre>  my $param = $client-&gt;param('name');
  $client   = $client-&gt;param(name =&gt; 'value');
</pre> <h3>add_channel</h3>
<pre>  my $channel = Mojo::RabbitMQ::Client::Channel-&gt;new();
  ...
  $channel    = $client-&gt;add_channel($channel);
  $channel-&gt;open;
</pre> <h3>open_channel</h3>
<pre>  my $channel = Mojo::RabbitMQ::Client::Channel-&gt;new();
  ...
  $client-&gt;open_channel($channel);
</pre> <h3>delete_channel</h3>
<pre>  my $removed = $client-&gt;delete_channel($channel-&gt;id);
</pre> <h2>SUPPORTED QUERY PARAMETERS</h2>
<p>There's no formal specification, nevertheless a list of common parameters recognized by officially supported RabbitMQ clients is maintained here: &lt;https://www.rabbitmq.com/uri-query-parameters.html&gt;.</p>
<p>Some shortcuts are also supported, you'll find them in parenthesis.</p>
<p>Aliases are less significant, so when both are specified only primary value will be used.</p> <h3>cacertfile (<i>ca</i>)</h3>
<p>Path to Certificate Authority file for TLS.</p> <h3>certfile (<i>cert</i>)</h3>
<p>Path to the client certificate file for TLS.</p> <h3>keyfile (<i>key</i>)</h3>
<p>Path to the client certificate private key file for TLS.</p> <h3>fail_if_no_peer_cert (<i>verify</i>)</h3>
<p>TLS verification mode, defaults to 0x01 on the client-side if a certificate authority file has been provided, or 0x00 otherwise.</p> <h3>auth_mechanism</h3>
<p>Sets the AMQP authentication mechanism. Defaults to AMQPLAIN. AMQPLAIN and EXTERNAL are supported; EXTERNAL will only work if Mojo::RabbitMQ::Client does not need to do anything beyond passing along a username and password if specified.</p> <h3>heartbeat</h3>
<p>Sets requested heartbeat timeout, just like &quot;heartbeat_timeout&quot; attribute.</p> <h3>connection_timeout (<i>timeout</i>)</h3>
<p>Sets connection timeout - see connection_timeout attribute.</p> <h3>channel_max</h3>
<p>Sets maximum number of channels - see max_channels attribute.</p> <h2>SEE ALSO</h2>
<p>Mojo::RabbitMQ::Client::Channel, Mojo::RabbitMQ::Client::Consumer, Mojo::RabbitMQ::Client::Publisher</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2015-2019, Sebastian Podjasek and others</p>
<p>Based on AnyEvent::RabbitMQ - Copyright (C) 2010 Masahito Ikuta, maintained by &quot;bobtfish@bobtfish.net&quot;</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
<p>Contains AMQP specification (<i>shared/amqp0-9-1.stripped.extended.xml</i>) licensed under BSD-style license.</p>
