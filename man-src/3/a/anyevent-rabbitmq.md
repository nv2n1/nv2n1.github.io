---
title: "AnyEvent::RabbitMQ(3)"
name: "anyevent-rabbitmq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-rabbitmq/"
description: "AnyEvent::RabbitMQ – An asynchronous and multi channel Perl AMQP client."
---

<p>AnyEvent::RabbitMQ – An asynchronous and multi channel Perl AMQP client.</p> <h2>SYNOPSIS</h2>
<pre><code>  use AnyEvent::RabbitMQ;
  my $cv = AnyEvent-&gt;condvar;
  my $ar = AnyEvent::RabbitMQ-&gt;new-&gt;load_xml_spec()-&gt;connect(
      host       =&gt; 'localhost',
      port       =&gt; 5672,
      user       =&gt; 'guest',
      pass       =&gt; 'guest',
      vhost      =&gt; '/',
      timeout    =&gt; 1,
      tls        =&gt; 0, # Or 1 if you'd like SSL
      tls_ctx    =&gt; $anyevent_tls # or a hash of AnyEvent::TLS options.
      tune       =&gt; { heartbeat =&gt; 30, channel_max =&gt; $whatever, frame_max = $whatever },
      nodelay    =&gt; 1, # Reduces latency by disabling Nagle's algorithm
      on_success =&gt; sub {
          my $ar = shift;
          $ar-&gt;open_channel(
              on_success =&gt; sub {
                  my $channel = shift;
                  $channel-&gt;declare_exchange(
                      exchange   =&gt; 'test_exchange',
                      on_success =&gt; sub {
                          $cv-&gt;send('Declared exchange');
                      },
                      on_failure =&gt; $cv,
                  );
              },
              on_failure =&gt; $cv,
              on_close   =&gt; sub {
                  my $method_frame = shift-&gt;method_frame;
                  die $method_frame-&gt;reply_code, $method_frame-&gt;reply_text;
              },
          );
      },
      on_failure =&gt; $cv,
      on_read_failure =&gt; sub { die @_ },
      on_return  =&gt; sub {
          my $frame = shift;
          die "Unable to deliver ", Dumper($frame);
      },
      on_close   =&gt; sub {
          my $why = shift;
          if (ref($why)) {
              my $method_frame = $why-&gt;method_frame;
              die $method_frame-&gt;reply_code, ": ", $method_frame-&gt;reply_text;
          }
          else {
              die $why;
          }
      },
  );
  print $cv-&gt;recv, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>AnyEvent::RabbitMQ is an AMQP(Advanced Message Queuing Protocol) client library, that is intended to allow you to interact with AMQP-compliant message brokers/servers such as RabbitMQ in an asynchronous fashion.</p>
<p>You can use AnyEvent::RabbitMQ to -</p>

<pre>  * Declare and delete exchanges
  * Declare, delete, bind and unbind queues
  * Set QoS and confirm mode
  * Publish, consume, get, ack, recover and reject messages
  * Select, commit and rollback transactions
</pre>
<p>Most of these actions can be done through AnyEvent::RabbitMQ::Channel. Please see the documentation there for more details.</p>
<p>AnyEvent::RabbitMQ is known to work with RabbitMQ versions 2.5.1 and versions 0-8 and 0-9-1 of the AMQP specification.</p>
<p>This client is the non-blocking version, for a blocking version with a similar API, see Net::RabbitFoot.</p> <h2>AUTHOR</h2>
<p>Masahito Ikuta &lt;cooldaemon@gmail.com&gt;</p> <h2>MAINTAINER</h2>
<p>Currently maintained by &quot;&lt;bobtfish@bobtfish.net&gt;&quot; due to the original author being missing in action.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010, the above named author(s).</p>  <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
