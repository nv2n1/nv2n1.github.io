---
title: "AtomBus(3)"
name: "atombus"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atombus/"
description: "AtomBus – An AtomPub server for messaging."
---

<p>AtomBus – An AtomPub server for messaging.</p> <h2>VERSION</h2>
<p>version 1.0405</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer;
    use AtomBus;
    dance;</code></pre><h2>DESCRIPTION</h2>
<p>AtomBus is an AtomPub server that can be used for messaging. The idea is that atom feeds can correspond to conceptual queues or buses. AtomBus is built on top of the Dancer framework. It is also pubsubhubbub friendly.</p>
<p>These examples assume that you have configured your web server to point HTTP requests starting with /atombus to your AtomBus server (see &quot;DEPLOYMENT&quot;). To publish an entry, make a HTTP POST request:</p>

<pre>    $ curl -d '&lt;entry&gt; &lt;title&gt;allo&lt;/title&gt; &lt;content type=&quot;xhtml&quot;&gt;
      &lt;div xmlns=&quot;http://www.w3.org/1999/xhtml&quot; &gt;an important message&lt;/div&gt;
      &lt;/content&gt; &lt;/entry&gt;' http://localhost/atombus/feeds/widgets
</pre>
<p>That adds a new entry to a feed titled widgets. If that feed didn't exist before, it will be created for you. To retrieve the widgets feed, make a HTTP GET request:</p>

<pre>    $ curl http://localhost/atombus/feeds/widgets
</pre>
<p>Clients can request only entries that came after the last entry they processed. They can do this by providing the id of the last message as the start_after parameter:</p>

<pre>    $ curl http://localhost/atombus/feeds/widgets?start_after=42
</pre>
<p>Alternatively, you can provide a start_at param. This will retrieve entries starting with the given id:</p>

<pre>    $ curl http://localhost/atombus/feeds/widgets?start_at=42
</pre>
<p>HTTP ETags are also supported. The server responds with an ETag header for each request. The client can provide that ETag as the If-None-Match header. The following example will work the same as if the client provided a start_after parameter. Except that it will return an empty body and a 304 status if there are no new entries. This is the behavior that pubsubhubbub recommends &lt;http://code.google.com/p/pubsubhubbub/wiki/PublisherEfficiency&gt;.</p>

<pre>    $ curl -H 'If-None-Match: &quot;42&quot;' http://localhost/atombus/feeds/widgets
</pre>
<p>Note that the most messages you will get per request is determined by the page_size setting. If you do not specify a page_size setting, it defaults to 1000. This default may change in the future, so don't count on it.</p>
<p>AtomBus is mostly a proper implementation of the AtomPub protocol and will validate 100% against &lt;http://validator.w3.org/feed&gt;. One point where it diverges from the AtomPub spec is that feed entries are returned in fifo order. This is because a message consumer will most likely want to consume messages in the order that they were published. In the future, a config setting may be available to reverse the order.</p> <h2>CONFIGURATION</h2>
<p>Configuration can be achieved via a config.yml file or via the set keyword. To use the config.yml approach, you will need to install YAML. See the Dancer documentation for more information. The only required config setting is the dsn.</p>
<p>Example config.yml:</p>

<pre>    # Dancer specific config settings
    logger: file
    log: errors
    atombus:
        page_size: 100
        db:
            dsn:  dbi:mysql:database=atombus
            user: joe
            pass: momma
</pre>
<p>You can alternatively configure the server via the 'set' keyword in the source code. This approach does not require a config file.</p>

<pre>    use Dancer;
    use AtomBus;
    # Dancer specific config settings
    set logger      =&gt; 'file';
    set log         =&gt; 'debug';
    set show_errors =&gt; 1;
    set atombus =&gt; {
        page_size =&gt; 100,
        db =&gt; {
            dsn =&gt; 'dbi:SQLite:dbname=/var/local/atombus/atombus.db',
        }
    };
    dance;
</pre> <h2>DATABASE</h2>
<p>AtomBus is backed by a database. The dsn in the config must point to a database which you have write privileges to. The tables will be created automagically for you if they don't already exist. Of course that requires create table privileges. All databases supported by DBIx::Class are supported, which are most major databases including postgresql, sqlite, mysql and oracle.</p> <h2>DEPLOYMENT</h2>
<p>Deployment is very flexible. It can be run on a web server via CGI or FastCGI. It can also be run on any Plack web server. See Dancer::Deployment for more details.</p> <h3>FastCGI</h3>
<p>AtomBus can be run via FastCGI. This requires that you have the FCGI and Plack modules installed. Here is an example FastCGI script. It assumes your AtomBus server is in the file atombus.pl.</p>

<pre>    #!/usr/bin/env perl
    use Dancer ':syntax';
    use Plack::Handler::FCGI;
    my $app = do &quot;/path/to/atombus.pl&quot;;
    my $server = Plack::Handler::FCGI-&gt;new(nproc =&gt; 5, detach =&gt; 1);
    $server-&gt;run($app);
</pre>
<p>Here is an example lighttpd config. It assumes you named the above file atombus.fcgi.</p>

<pre>    fastcgi.server += (
        &quot;/atombus&quot; =&gt; ((
            &quot;socket&quot; =&gt; &quot;/tmp/fcgi.sock&quot;,
            &quot;check-local&quot; =&gt; &quot;disable&quot;,
            &quot;bin-path&quot; =&gt; &quot;/path/to/atombus.fcgi&quot;,
        )),
    )
</pre>
<p>Now AtomBus will be running via FastCGI under /atombus.</p> <h3>Plack</h3>
<p>AtomBus can be run with any Plack web server. Just run:</p>

<pre>    plackup atombus.pl
</pre>
<p>You can change the Plack web server via the -s option to plackup.</p> <h2>MOTIVATION</h2>
<p>I like messaging systems because they make it so easy to create scalable applications. Existing message brokers are great for creating message queues. But once a consumer reads a message off of a queue, it is not available for other consumers. I needed a system to publish events such that multiple heterogeneous services could subscribe to them. So I really needed a message bus, not a message queue. I could for example have used something called topics in ActiveMQ, but I have found ActiveMQ to be broken in general. An instance I manage has to be restarted daily. AtomBus on the other hand will be extremely stable, because it is so simple. It is in essence just a simple interface to a database. As long as your database and web server are up, AtomBus will be there for you. And there are many ways to add redundancy to databases and web heads. Another advantage of using AtomBus is that Atom is a well known standard. Everyone already has a client for it, their browser. Aren't standards great! By the way, if you just need message queues, try POE::Component::MessageQueue. It rocks. If you need a message bus, give AtomBus a shot.</p> <h2>AUTHOR</h2>
<p>Naveed Massjouni &lt;naveedm9@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Naveed Massjouni.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
