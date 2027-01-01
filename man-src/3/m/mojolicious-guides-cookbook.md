---
title: "Mojolicious::Guides::Cookbook(3)"
name: "mojolicious-guides-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides-cookbook/"
description: "Mojolicious::Guides::Cookbook – Cooking with Mojolicious"
---

<p>Mojolicious::Guides::Cookbook – Cooking with Mojolicious</p> <h2>OVERVIEW</h2>
<p>This document contains many fun recipes for cooking with Mojolicious.</p> <h2>CONCEPTS</h2>
<p>Essentials every Mojolicious developer should know.</p> <h3>Blocking and non-blocking operations</h3>
<p>A <i>blocking</i> operation is a subroutine that blocks the execution of the calling subroutine until the subroutine is finished.</p>

<pre>  sub foo {
    my $result = blocking_subroutine();
    ...
  }
</pre>
<p>A <i>non-blocking</i> operation on the other hand lets the calling subroutine continue execution even though the subroutine is not yet finished. Instead of waiting, the calling subroutine passes along a callback to be executed once the subroutine is finished, this is called continuation-passing style.</p>

<pre>  sub foo {
    non_blocking_subroutine(sub ($result) {
      ...
    });
    ...
  }
</pre>
<p>While Mojolicious has been designed from the ground up for non-blocking I/O and event loops, it is not possible to magically make Perl code non-blocking. You have to use specialized non-blocking code available through modules like Mojo::IOLoop and Mojo::UserAgent, or third-party event loops. You can wrap your blocking code in subprocesses though to prevent it from interfering with your non-blocking code.</p> <h3>Event loops</h3>
<p>An event loop is basically a loop that continually tests for external events and executes the appropriate callbacks to handle them, it is often the main loop in a program. Non-blocking tests for readability/writability of file descriptors and timers are commonly used events for highly scalable network servers, because they allow a single process to handle thousands of client connections concurrently.</p>

<pre>  while (1) {
    my @readable = test_fds_for_readability();
    handle_readable_fds(@readable);
    my @writable = test_fds_for_writability();
    handle_writable_fds(@writable);
    my @expired = test_timers();
    handle_timers(@expired);
  }
</pre>
<p>In Mojolicious this event loop is Mojo::IOLoop.</p> <h3>Reverse proxy</h3>
<p>A reverse proxy architecture is a deployment technique used in many production environments, where a <i>reverse proxy</i> server is put in front of your application to act as the endpoint accessible by external clients. It can provide a lot of benefits, like terminating SSL connections from the outside, limiting the number of concurrent open sockets towards the Mojolicious application (or even using Unix sockets), balancing load across multiple instances, or supporting several applications through the same IP/port.</p>

<pre>                   ..........................................
                   :                                        :
   +--------+      :  +-----------+      +---------------+  :
   |        |--------&gt;|           |      |               |  :
   | client |      :  |  reverse  |-----&gt;|  Mojolicious  |  :
   |        |&lt;--------|   proxy   |      |  application  |  :
   +--------+      :  |           |&lt;-----|               |  :
                   :  +-----------+      +---------------+  :
                   :                                        :
                   .. system boundary (e.g. same host) ......
</pre>
<p>This setup introduces some problems, though: the application will receive requests from the reverse proxy instead of the original client; the address/hostname where your application lives internally will be different from the one visible from the outside; and if terminating SSL, the reverse proxy exposes services via HTTPS while using HTTP towards the Mojolicious application.</p>
<p>As an example, compare a sample request from the client and what the Mojolicious application receives:</p>

<pre>   client                       reverse proxy                Mojolicious app
    __|__              _______________|______________             ____|____
   /     \            /                              \           /         \
   1.2.3.4 --HTTPS--&gt; api.example.com      10.20.30.39 --HTTP--&gt; 10.20.30.40
   GET /foo/1 HTTP/1.1                |    GET /foo/1 HTTP/1.1
   Host: api.example.com              |    Host: 10.20.30.40
   User-Agent: Firefox                |    User-Agent: ShinyProxy/1.2
   ...                                |    ...
</pre>
<p>However, now the client address is no longer available (which might be useful for analytics, or Geo-IP) and URLs generated via &quot;url_for&quot; in Mojolicious::Controller will look like this:</p>

<pre>   http://10.20.30.40/bar/2
</pre>
<p>instead of something meaningful for the client, like this:</p>

<pre>   https://api.example.com/bar/2
</pre>
<p>To solve these problems, you can configure your reverse proxy to send the missing data (see &quot;Nginx&quot; and &quot;Apache/mod_proxy&quot;) and tell your application about it by setting the environment variable &quot;MOJO_REVERSE_PROXY&quot;. In more complex situations, usually involving multiple proxies or proxies that live outside your network, it can be necessary to tell the application from which ip addresses to expect proxy requests by setting &quot;MOJO_TRUSTED_PROXIES&quot; to a list of comma separated addresses or CIDR networks. For even finer control, &quot;Rewriting&quot; includes examples of how the changes could be implemented manually.</p> <h2>DEPLOYMENT</h2>
<p>Getting Mojolicious and Mojolicious::Lite applications running on different platforms. Note that many real-time web features are based on the Mojo::IOLoop event loop, and therefore require one of the built-in web servers to be able to use them to their full potential.</p> <h3>Built-in web server</h3>
<p>Mojolicious contains a very portable non-blocking I/O HTTP and WebSocket server with Mojo::Server::Daemon. It is usually used during development and in the construction of more advanced web servers, but is solid and fast enough for small to mid sized applications.</p>

<pre>  $ ./script/my_app daemon
  Web application available at http://127.0.0.1:3000
</pre>
<p>It is available to every application through the command Mojolicious::Command::daemon, which has many configuration options and is known to work on every platform Perl works on with its single-process architecture.</p>

<pre>  $ ./script/my_app daemon -h
  ...List of available options...
</pre>
<p>Another huge advantage is that it supports TLS and WebSockets out of the box, a development certificate for testing purposes is built right in, so it just works, but you can specify all listen locations supported by &quot;listen&quot; in Mojo::Server::Daemon.</p>

<pre>  $ ./script/my_app daemon -l https://[::]:3000
  Web application available at https://[::]:3000
</pre>
<p>To manage the web server with systemd, you can use a unit configuration file like this.</p>

<pre>  [Unit]
  Description=My Mojolicious application
  After=network.target
  [Service]
  Type=simple
  User=sri
  ExecStart=/home/sri/myapp/script/my_app daemon -m production -l http://*:8080
  [Install]
  WantedBy=multi-user.target
</pre> <h3>Pre-forking</h3>
<p>For bigger applications Mojolicious contains the UNIX optimized pre-forking web server Mojo::Server::Prefork, which can take advantage of multiple CPU cores and copy-on-write memory management to scale up to thousands of concurrent client connections.</p>

<pre>  Mojo::Server::Prefork
  |- Mojo::Server::Daemon [1]
  |- Mojo::Server::Daemon [2]
  |- Mojo::Server::Daemon [3]
  +- Mojo::Server::Daemon [4]
</pre>
<p>It is based on Mojo::Server::Daemon and available to every application through the command Mojolicious::Command::prefork.</p>

<pre>  $ ./script/my_app prefork
  Web application available at http://127.0.0.1:3000
</pre>
<p>Since all built-in web servers are based on the Mojo::IOLoop event loop, they scale best with non-blocking operations. But if your application for some reason needs to perform many blocking operations, you can improve performance by increasing the number of worker processes and decreasing the number of concurrent connections each worker is allowed to handle (often as low as 1).</p>

<pre>  $ ./script/my_app prefork -m production -w 10 -c 1
  Web application available at http://127.0.0.1:3000
</pre>
<p>During startup your application is preloaded in the manager process, which does not run an event loop, so you can use &quot;next_tick&quot; in Mojo::IOLoop to run code whenever a new worker process has been forked and its event loop gets started.</p>

<pre>  use Mojolicious::Lite;
  Mojo::IOLoop-&gt;next_tick(sub ($ioloop) {
    app-&gt;log-&gt;info(&quot;Worker $$ star...ALL GLORY TO THE HYPNOTOAD!&quot;);
  });
  get '/' =&gt; {text =&gt; 'Hello Wor...ALL GLORY TO THE HYPNOTOAD!'};
  app-&gt;start;
</pre>
<p>And to manage the pre-forking web server with systemd, you can use a unit configuration file like this.</p>

<pre>  [Unit]
  Description=My Mojolicious application
  After=network.target
  [Service]
  Type=simple
  User=sri
  ExecStart=/home/sri/myapp/script/my_app prefork -m production -l http://*:8080
  [Install]
  WantedBy=multi-user.target
</pre> <h3>Morbo</h3>
<p>After reading the Mojolicious::Guides::Tutorial, you should already be familiar with Mojo::Server::Morbo.</p>

<pre>  Mojo::Server::Morbo
  +- Mojo::Server::Daemon
</pre>
<p>It is basically a restarter that forks a new Mojo::Server::Daemon web server whenever a file in your project changes, and should therefore only be used during development. To start applications with it you can use the morbo script.</p>

<pre>  $ morbo ./script/my_app
  Web application available at http://127.0.0.1:3000
</pre> <h3>Containers</h3>
<p>There are many ways to go cloud-native with Mojolicious. To get you started with containerizing your web applications we will explore one of them in this recipe. First, you will need to declare the CPAN dependencies of your application, for example in a &quot;Makefile.PL&quot; file. This should always include at the very least Mojolicious itself.</p>

<pre>  use strict;
  use warnings;
  use ExtUtils::MakeMaker;
  WriteMakefile(
    VERSION   =&gt; '0.01',
    PREREQ_PM =&gt; {
      'Mojolicious' =&gt; '8.65',
      'Mojolicious::Plugin::Status' =&gt; '1.12'
    },
    test =&gt; {TESTS =&gt; 't/*.t'}
  );
</pre>
<p>The helper command Mojolicious::Command::Author::generate::makefile can also generate a minimal &quot;Makefile.PL&quot; for you.</p>

<pre>  $ ./myapp.pl generate makefile
  ...
</pre>
<p>And then we are going to need a &quot;Dockerfile&quot; describing the container. A very simple one will do for now.</p>

<pre>  FROM perl
  WORKDIR /opt/myapp
  COPY . .
  RUN cpanm --installdeps -n .
  EXPOSE 3000
  CMD ./myapp.pl prefork
</pre>
<p>It uses the latest Perl container &lt;https://hub.docker.com/_/perl&gt; from Docker Hub, copies all the contents of your application directory into the container, installs CPAN dependencies with App::cpanminus, and then starts the application on port 3000 with the pre-forking web server. With Mojolicious::Command::Author::generate::dockerfile there is also a helper command to generate a minimal &quot;Dockerfile&quot; for you.</p>

<pre>  $ ./myapp.pl generate dockerfile
  ...
</pre>
<p>To build and deploy our container there are also many options available, here we will simply use Docker.</p>

<pre>  $ docker build -t myapp_image .
  ...
  $ docker run -d -p 3000:3000 --name myapp_container myapp_image
  ...
</pre>
<p>And now your web application should be deployed as a container under &quot;http://127.0.0.1:3000&quot;. For more information and many more container deployment options we recommend the Docker &lt;https://docs.docker.com/&gt; and Kubernetes &lt;https://kubernetes.io/docs/&gt; documentation.</p> <h3>Hypnotoad</h3>
<p>Hypnotoad is based on the Mojo::Server::Prefork web server, and adds some features especially optimized for high availability non-containerized production environments. To start applications with it you can use the hypnotoad script, which listens on port 8080, automatically daemonizes the server process and defaults to &quot;production&quot; mode for Mojolicious and Mojolicious::Lite applications.</p>

<pre>  $ hypnotoad ./script/my_app
</pre>
<p>Many configuration settings can be tweaked right from within your application with &quot;config&quot; in Mojolicious, for a full list see &quot;SETTINGS&quot; in Mojo::Server::Hypnotoad.</p>

<pre>  use Mojolicious::Lite;
  app-&gt;config(hypnotoad =&gt; {listen =&gt; ['http://*:80']});
  get '/' =&gt; {text =&gt; 'Hello Wor...ALL GLORY TO THE HYPNOTOAD!'};
  app-&gt;start;
</pre>
<p>Or just add a &quot;hypnotoad&quot; section to your Mojolicious::Plugin::Config, Mojolicious::Plugin::JSONConfig or Mojolicious::Plugin::NotYAMLConfig configuration file.</p>

<pre>  # myapp.conf
  {
    hypnotoad =&gt; {
      listen  =&gt; ['https://*:443?cert=/etc/server.crt&amp;key=/etc/server.key'],
      workers =&gt; 10
    }
  };
</pre>
<p>But one of its biggest advantages is the support for effortless zero downtime software upgrades (hot deployment). That means you can upgrade Mojolicious, Perl or even system libraries at runtime without ever stopping the server or losing a single incoming connection, just by running the command above again.</p>

<pre>  $ hypnotoad ./script/my_app
  Starting hot deployment for Hypnotoad server 31841.
</pre>
<p>You might also want to enable proxy support if you're using Hypnotoad behind a reverse proxy. This allows Mojolicious to automatically pick up the &quot;X-Forwarded-For&quot; and &quot;X-Forwarded-Proto&quot; headers.</p>

<pre>  # myapp.conf
  {hypnotoad =&gt; {proxy =&gt; 1}};
</pre>
<p>To manage Hypnotoad with systemd, you can use a unit configuration file like this.</p>

<pre>  [Unit]
  Description=My Mojolicious application
  After=network.target
  [Service]
  Type=forking
  User=sri
  PIDFile=/home/sri/myapp/script/hypnotoad.pid
  ExecStart=/path/to/hypnotoad /home/sri/myapp/script/my_app
  ExecReload=/path/to/hypnotoad /home/sri/myapp/script/my_app
  KillMode=process
  [Install]
  WantedBy=multi-user.target
</pre> <h3>Zero downtime software upgrades</h3>
<p>Hypnotoad makes zero downtime software upgrades (hot deployment) very simple, as you can see above, but on modern operating systems that support the &quot;SO_REUSEPORT&quot; socket option, there is also another method available that works with all built-in web servers.</p>

<pre>  $ ./script/my_app prefork -P /tmp/first.pid -l http://*:8080?reuse=1
  Web application available at http://127.0.0.1:8080
</pre>
<p>All you have to do, is to start a second web server listening to the same port, and stop the first web server gracefully afterwards.</p>

<pre>  $ ./script/my_app prefork -P /tmp/second.pid -l http://*:8080?reuse=1
  Web application available at http://127.0.0.1:8080
  $ kill -s TERM `cat /tmp/first.pid`
</pre>
<p>Just remember that both web servers need to be started with the &quot;reuse&quot; parameter.</p> <h3>Nginx</h3>
<p>One of the most popular setups these days is Hypnotoad behind an Nginx &lt;https://nginx.org&gt; reverse proxy, which even supports WebSockets in newer versions.</p>

<pre>  upstream myapp {
    server 127.0.0.1:8080;
  }
  server {
    listen 80;
    server_name localhost;
    location / {
      proxy_pass http://myapp;
      proxy_http_version 1.1;
      proxy_set_header Upgrade $http_upgrade;
      proxy_set_header Connection &quot;upgrade&quot;;
      proxy_set_header Host $host;
      proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
      proxy_set_header X-Forwarded-Proto $scheme;
    }
  }
</pre> <h3>Apache/mod_proxy</h3>
<p>Another good reverse proxy is Apache &lt;https://httpd.apache.org&gt; with &quot;mod_proxy&quot;, the configuration looks quite similar to the Nginx one above. And if you need WebSocket support, newer versions come with &quot;mod_proxy_wstunnel&quot;.</p>

<pre>  &lt;VirtualHost *:80&gt;
    ServerName localhost
    &lt;Proxy *&gt;
      Require all granted
    &lt;/Proxy&gt;
    ProxyRequests Off
    ProxyPreserveHost On
    ProxyPass /echo ws://localhost:8080/echo
    ProxyPass / http://localhost:8080/ keepalive=On
    ProxyPassReverse / http://localhost:8080/
    RequestHeader set X-Forwarded-Proto &quot;http&quot;
  &lt;/VirtualHost&gt;
</pre> <h3>Apache/CGI</h3>
<p>&quot;CGI&quot; is supported out of the box and your Mojolicious application will automatically detect that it is executed as a &quot;CGI&quot; script. Its use in production environments is discouraged though, because as a result of how &quot;CGI&quot; works, it is very slow and many web servers are making it exceptionally hard to configure properly. Additionally, many real-time web features, such as WebSockets, are not available.</p>

<pre>  ScriptAlias / /home/sri/my_app/script/my_app/
</pre> <h3>Envoy</h3>
<p>Mojolicious applications can be deployed on cloud-native environments that use Envoy &lt;https://www.envoyproxy.io&gt;, such as with this reverse proxy configuration similar to the Apache and Nginx ones above.</p>

<pre>  static_resources:
    listeners:
    - name: listener_0
      address:
        socket_address: { address: 0.0.0.0, port_value: 80 }
      filter_chains:
      - filters:
        - name: envoy.filters.network.http_connection_manager
          typed_config:
            &quot;@type&quot;: type.googleapis.com/envoy.extensions.filters.network.http_connection_manager.v3.HttpConnectionManager
            codec_type: auto
            stat_prefix: index_http
            route_config:
              name: local_route
              virtual_hosts:
              - name: service
                domains: [&quot;*&quot;]
                routes:
                - match:
                    prefix: &quot;/&quot;
                  route:
                    cluster: local_service
            upgrade_configs:
            - upgrade_type: websocket
            http_filters:
            - name: envoy.filters.http.router
              typed_config:
    clusters:
    - name: local_service
      connect_timeout: 0.25s
      type: strict_dns
      lb_policy: round_robin
      load_assignment:
        cluster_name: local_service
        endpoints:
        - lb_endpoints:
          - endpoint:
              address:
                socket_address: { address: mojo, port_value: 8080 }
</pre>
<p>While this configuration works for simple applications, Envoy's typical use case is for implementing proxies of applications as a &quot;service mesh&quot; providing advanced filtering, load balancing, and observability features, such as seen in Istio &lt;https://istio.io/latest/docs/ops/deployment/architecture/&gt;. For more examples, visit the Envoy documentation &lt;https://www.envoyproxy.io/docs/envoy/latest/start/start&gt;.</p> <h3>PSGI/Plack</h3>
<p>PSGI is an interface between Perl web frameworks and web servers, and Plack is a Perl module and toolkit that contains PSGI middleware, helpers and adapters to web servers. PSGI and Plack are inspired by Python's WSGI and Ruby's Rack. Mojolicious applications are ridiculously simple to deploy with Plack, but be aware that many real-time web features, such as WebSockets, are not available.</p>

<pre>  $ plackup ./script/my_app
</pre>
<p>Plack provides many server and protocol adapters for you to choose from, such as &quot;FCGI&quot;, &quot;uWSGI&quot; and &quot;mod_perl&quot;.</p>

<pre>  $ plackup ./script/my_app -s FCGI -l /tmp/myapp.sock
</pre>
<p>The &quot;MOJO_REVERSE_PROXY&quot; environment variable can be used to enable proxy support, this allows Mojolicious to automatically pick up the &quot;X-Forwarded-For&quot; and &quot;X-Forwarded-Proto&quot; headers.</p>

<pre>  $ MOJO_REVERSE_PROXY=1 plackup ./script/my_app
</pre>
<p>If an older server adapter is unable to correctly detect the application home directory, you can simply use the &quot;MOJO_HOME&quot; environment variable.</p>

<pre>  $ MOJO_HOME=/home/sri/my_app plackup ./script/my_app
</pre>
<p>There is no need for a &quot;.psgi&quot; file, just point the server adapter at your application script, it will automatically act like one if it detects the presence of a &quot;PLACK_ENV&quot; environment variable.</p> <h3>Plack middleware</h3>
<p>Wrapper scripts like &quot;myapp.fcgi&quot; are a great way to separate deployment and application logic.</p>

<pre>  #!/usr/bin/env plackup -s FCGI
  use Plack::Builder;
  builder {
    enable 'Deflater';
    require './script/my_app';
  };
</pre>
<p>Mojo::Server::PSGI can be used directly to load and customize applications in the wrapper script.</p>

<pre>  #!/usr/bin/env plackup -s FCGI
  use Mojo::Server::PSGI;
  use Plack::Builder;
  builder {
    enable 'Deflater';
    my $server = Mojo::Server::PSGI-&gt;new;
    $server-&gt;load_app('./script/my_app');
    $server-&gt;app-&gt;config(foo =&gt; 'bar');
    $server-&gt;to_psgi_app;
  };
</pre>
<p>But you could even use middleware right in your application.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Plack::Builder;
  get '/welcome' =&gt; sub ($c) {
    $c-&gt;render(text =&gt; 'Hello Mojo!');
  };
  builder {
    enable 'Deflater';
    app-&gt;start;
  };
</pre> <h3>Rewriting</h3>
<p>Sometimes you might have to deploy your application in a blackbox environment where you can't just change the server configuration or behind a reverse proxy that passes along additional information with &quot;X-Forwarded-*&quot; headers. In such cases you can use the hook &quot;before_dispatch&quot; in Mojolicious to rewrite incoming requests.</p>

<pre>  # Change scheme if &quot;X-Forwarded-HTTPS&quot; header is set
  $app-&gt;hook(before_dispatch =&gt; sub ($c) {
    $c-&gt;req-&gt;url-&gt;base-&gt;scheme('https')
      if $c-&gt;req-&gt;headers-&gt;header('X-Forwarded-HTTPS');
  });
</pre>
<p>Since reverse proxies generally don't pass along information about path prefixes your application might be deployed under, rewriting the base path of incoming requests is also quite common. This allows &quot;url_for&quot; in Mojolicious::Controller for example, to generate portable URLs based on the current environment.</p>

<pre>  # Move first part and slash from path to base path in production mode
  $app-&gt;hook(before_dispatch =&gt; sub ($c) {
    push @{$c-&gt;req-&gt;url-&gt;base-&gt;path-&gt;trailing_slash(1)},
      shift @{$c-&gt;req-&gt;url-&gt;path-&gt;leading_slash(0)};
  }) if $app-&gt;mode eq 'production';
</pre>
<p>Mojo::URL objects are very easy to manipulate, just make sure that the URL (&quot;foo/bar?baz=yada&quot;), which represents the routing destination, is always relative to the base URL (&quot;http://example.com/myapp/&quot;), which represents the deployment location of your application.</p> <h3>Deployment specific plugins</h3>
<p>Deployment specific 3rd party plugins such as Mojolicious::Plugin::SetUserGroup do not need to be included in your application code. They can also be loaded later on via the reserved &quot;plugins&quot; value for Mojolicious applications that are using any one of the built-in configuration plugins Mojolicious::Plugin::Config, Mojolicious::Plugin::JSONConfig or Mojolicious::Plugin::NotYAMLConfig.</p>

<pre>  # myapp.conf
  {
    plugins =&gt; [
      {SetUserGroup =&gt; {user =&gt; 'sri', group =&gt; 'staff'}}
    ]
  };
</pre> <h3>Application embedding</h3>
<p>From time to time you might want to reuse parts of Mojolicious applications like configuration files, database connection or helpers for other scripts, with this little Mojo::Server based mock server you can just embed them.</p>

<pre>  use Mojo::Server;
  # Load application with mock server
  my $server = Mojo::Server-&gt;new;
  my $app = $server-&gt;load_app('./myapp.pl');
  # Access fully initialized application
  say for @{$app-&gt;static-&gt;paths};
  say $app-&gt;config-&gt;{secret_identity};
  say $app-&gt;dumper({just =&gt; 'a helper test'});
  say $app-&gt;build_controller-&gt;render_to_string(template =&gt; 'foo');
</pre>
<p>The plugin Mojolicious::Plugin::Mount uses this functionality to allow you to combine multiple applications into one and deploy them together.</p>

<pre>  use Mojolicious::Lite;
  app-&gt;config(hypnotoad =&gt; {listen =&gt; ['http://*:80']});
  plugin Mount =&gt; {'test1.example.com' =&gt; '/home/sri/myapp1.pl'};
  plugin Mount =&gt; {'test2.example.com' =&gt; '/home/sri/myapp2.pl'};
  app-&gt;start;
</pre> <h3>Web server embedding</h3>
<p>You can also use &quot;one_tick&quot; in Mojo::IOLoop to embed the built-in web server Mojo::Server::Daemon into alien environments like foreign event loops that for some reason can't just be integrated with a new reactor backend.</p>

<pre>  use Mojolicious::Lite;
  use Mojo::IOLoop;
  use Mojo::Server::Daemon;
  # Normal action
  get '/' =&gt; {text =&gt; 'Hello World!'};
  # Connect application with web server and start accepting connections
  my $daemon = Mojo::Server::Daemon-&gt;new(app =&gt; app, listen =&gt; ['http://*:8080']);
  $daemon-&gt;start;
  # Call &quot;one_tick&quot; repeatedly from the alien environment
  Mojo::IOLoop-&gt;one_tick while 1;
</pre> <h2>REAL-TIME WEB</h2>
<p>The real-time web is a collection of technologies that include Comet (long polling), EventSource and WebSockets, which allow content to be pushed to consumers with long-lived connections as soon as it is generated, instead of relying on the more traditional pull model. All built-in web servers use non-blocking I/O and are based on the Mojo::IOLoop event loop, which provides many very powerful features that allow real-time web applications to scale up to thousands of concurrent client connections.</p> <h3>Backend web services</h3>
<p>Since Mojo::UserAgent is also based on the Mojo::IOLoop event loop, it won't block the built-in web servers when used non-blocking, even for high latency backend web services.</p>

<pre>  use Mojolicious::Lite -signatures;
  # Search MetaCPAN for &quot;mojolicious&quot;
  get '/' =&gt; sub ($c) {
    $c-&gt;ua-&gt;get('fastapi.metacpan.org/v1/module/_search?q=mojolicious' =&gt; sub ($ua, $tx) {
      $c-&gt;render('metacpan', hits =&gt; $tx-&gt;result-&gt;json-&gt;{hits}{hits});
    });
  };
  app-&gt;start;
  __DATA__
  @@ metacpan.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;MetaCPAN results for &quot;mojolicious&quot;&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      % for my $hit (@$hits) {
        &lt;p&gt;&lt;%= $hit-&gt;{_source}{release} %&gt;&lt;/p&gt;
      % }
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The callback passed to &quot;get&quot; in Mojo::UserAgent will be executed once the request to the backend web service has been finished, this is called continuation-passing style.</p> <h3>Synchronizing non-blocking operations</h3>
<p>Multiple non-blocking operations, such as concurrent requests, can be easily synchronized with promises and &quot;all&quot; in Mojo::Promise. You create Mojo::Promise objects manually or use methods like &quot;get_p&quot; in Mojo::UserAgent that create them for you.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::Promise;
  use Mojo::URL;
  # Search MetaCPAN for &quot;mojo&quot; and &quot;minion&quot;
  get '/' =&gt; sub ($c) {
    # Create two promises
    my $url   = Mojo::URL-&gt;new('http://fastapi.metacpan.org/v1/module/_search');
    my $mojo   = $c-&gt;ua-&gt;get_p($url-&gt;clone-&gt;query({q =&gt; 'mojo'}));
    my $minion = $c-&gt;ua-&gt;get_p($url-&gt;clone-&gt;query({q =&gt; 'minion'}));
    # Render a response once both promises have been resolved
    Mojo::Promise-&gt;all($mojo, $minion)-&gt;then(sub ($mojo, $minion) {
      $c-&gt;render(json =&gt; {
        mojo   =&gt; $mojo-&gt;[0]-&gt;result-&gt;json('/hits/hits/0/_source/release'),
        minion =&gt; $minion-&gt;[0]-&gt;result-&gt;json('/hits/hits/0/_source/release')
      });
    })-&gt;catch(sub ($err) {
      $c-&gt;reply-&gt;exception($err);
    })-&gt;wait;
  };
  app-&gt;start;
</pre>
<p>To create promises manually you just wrap your continuation-passing style APIs in functions that return promises. Here's an example for how &quot;get_p&quot; in Mojo::UserAgent works internally.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::Promise;
  # Wrap a user agent method with a promise
  my $ua = Mojo::UserAgent-&gt;new;
  sub get_p {
    my $promise = Mojo::Promise-&gt;new;
    $ua-&gt;get(@_ =&gt; sub ($ua, $tx) {
      my $err = $tx-&gt;error;
      $promise-&gt;resolve($tx) if !$err || $err-&gt;{code};
      $promise-&gt;reject($err-&gt;{message});
    });
    return $promise;
  }
  # Use our new promise generating function
  get_p('https://mojolicious.org')-&gt;then(sub ($tx) {
    say $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
  })-&gt;wait;
</pre>
<p>Promises have three states, they start out as &quot;pending&quot; and you call &quot;resolve&quot; in Mojo::Promise to transition them to &quot;fulfilled&quot;, or &quot;reject&quot; in Mojo::Promise to transition them to &quot;rejected&quot;.</p> <h3>async/await</h3>
<p>And if you have Future::AsyncAwait installed you can make using promises even easier. The &quot;async&quot; and &quot;await&quot; keywords are enabled with the &quot;-async_await&quot; flag of Mojo::Base, and make the use of closures with promises completely optional.</p>

<pre>  use Mojo::Base -strict, -async_await;
</pre>
<p>The &quot;async&quot; keyword is placed before the &quot;sub&quot; keyword, and means that this function always returns a promise. Returned values that are not Mojo::Promise objects will be wrapped in a resolved promise automatically. And if an exception gets thrown in the function it will result in a rejected promise.</p>

<pre>  use Mojo::Base -strict, -async_await;
  async sub hello_p {
    return 'Hello Mojo!';
  }
  hello_p()-&gt;then(sub { say @_ })-&gt;wait;
</pre>
<p>The &quot;await&quot; keyword on the other hand makes Perl wait for the promise to be settled. It then returns the fulfillment values or throws an exception with the rejection reason. While waiting, the event loop is free to perform other tasks however, so no resources are wasted.</p>

<pre>  use Mojo::Base -strict, -signatures, -async_await;
  use Mojo::UserAgent;
  use Mojo::URL;
  my $ua = Mojo::UserAgent-&gt;new;
  # Search MetaCPAN non-blocking for multiple terms sequentially
  async sub search_cpan_p ($terms) {
    my $cpan = Mojo::URL-&gt;new('http://fastapi.metacpan.org/v1/module/_search');
    my @urls = map { $cpan-&gt;clone-&gt;query(q =&gt; $_) } @$terms;
    for my $url (@urls) {
      my $tx = await $ua-&gt;get_p($url);
      say $tx-&gt;result-&gt;json('/hits/hits/0/_source/release');
    }
  }
  search_cpan_p(['mojo', 'minion'])-&gt;wait;
</pre>
<p>The loop above performs all requests sequentially, awaiting a result before sending the next request. But you can also perform those requests concurrently instead, by using methods like &quot;all&quot; in Mojo::Promise to combine multiple promises before awaiting the results.</p>

<pre>  use Mojo::Base -strict, -signatures, -async_await;
  use Mojo::Promise;
  use Mojo::UserAgent;
  use Mojo::URL;
  my $ua = Mojo::UserAgent-&gt;new;
  # Search MetaCPAN non-blocking for multiple terms concurrently
  async sub search_cpan_p ($terms) {
    my $cpan = Mojo::URL-&gt;new('http://fastapi.metacpan.org/v1/module/_search');
    my @urls = map { $cpan-&gt;clone-&gt;query(q =&gt; $_) } @$terms;
    my @promises = map { $ua-&gt;get_p($_) } @urls;
    my @results  = await Mojo::Promise-&gt;all(@promises);
    for my $result (@results) {
      say $result-&gt;[0]-&gt;result-&gt;json('/hits/hits/0/_source/release');
    }
  }
  search_cpan_p(['mojo', 'minion'])-&gt;wait;
</pre>
<p>All of this also means that you can use normal Perl exception handling again. Even many 3rd party exception handling modules from CPAN work just fine.</p>

<pre>  use Mojo::Base -strict, -async_await;
  use Mojo::Promise;
  # Catch a non-blocking exception
  async sub hello_p {
    eval { await Mojo::Promise-&gt;reject('This is an exception') };
    if (my $err = $@) { warn &quot;Error: $err&quot; }
  }
  hello_p()-&gt;wait;
</pre>
<p>And it works just the same in Mojolicious and Mojolicious::Lite applications. Just declare your actions with the &quot;async&quot; keyword and use &quot;await&quot; to wait for promises to be &quot;fulfilled&quot; or &quot;rejected&quot;.</p>

<pre>  use Mojolicious::Lite -signatures, -async_await;
  # Request HTML titles from two sites non-blocking
  get '/' =&gt; async sub ($c) {
    my $mojo_tx    = await $c-&gt;ua-&gt;get_p('https://mojolicious.org');
    my $mojo_title = $mojo_tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
    my $cpan_tx    = await $c-&gt;ua-&gt;get_p('https://metacpan.org');
    my $cpan_title = $cpan_tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
    $c-&gt;render(json =&gt; {mojo =&gt; $mojo_title, cpan =&gt; $cpan_title});
  };
  app-&gt;start;
</pre>
<p>Promises returned by actions will automatically get the default Mojolicious exception handler attached. Making it much harder to ever miss a non-blocking exception again, even if you forgot to handle it yourself.</p> <h3>Timers</h3>
<p>Timers, another primary feature of the event loop, are created with &quot;timer&quot; in Mojo::IOLoop and can, for example, be used to delay rendering of a response, and unlike &quot;sleep&quot;, won't block any other requests that might be processed concurrently.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::IOLoop;
  # Wait 3 seconds before rendering a response
  get '/' =&gt; sub ($c) {
    Mojo::IOLoop-&gt;timer(3 =&gt; sub ($ioloop) {
      $c-&gt;render(text =&gt; 'Delayed by 3 seconds!');
    });
  };
  app-&gt;start;
</pre>
<p>Recurring timers created with &quot;recurring&quot; in Mojo::IOLoop are slightly more powerful, but need to be stopped manually, or they would just keep getting emitted.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::IOLoop;
  # Count to 5 in 1 second steps
  get '/' =&gt; sub ($c) {
    # Start recurring timer
    my $i = 1;
    my $id = Mojo::IOLoop-&gt;recurring(1 =&gt; sub ($ioloop) {
      $c-&gt;write_chunk($i);
      $c-&gt;finish if $i++ == 5;
    });
    # Stop recurring timer
    $c-&gt;on(finish =&gt; sub ($c) { Mojo::IOLoop-&gt;remove($id) });
  };
  app-&gt;start;
</pre>
<p>Timers are not tied to a specific request or connection, and can even be created at startup time.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::IOLoop;
  # Check title in the background every 10 seconds
  my $title = 'Got no title yet.';
  Mojo::IOLoop-&gt;recurring(10 =&gt; sub ($ioloop) {
    app-&gt;ua-&gt;get('https://mojolicious.org' =&gt; sub ($ua, $tx) {
      $title = $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
    });
  });
  # Show current title
  get '/' =&gt; sub ($c) {
    $c-&gt;render(json =&gt; {title =&gt; $title});
  };
  app-&gt;start;
</pre>
<p>Just remember that all these non-blocking operations are processed cooperatively, so your callbacks shouldn't block for too long.</p> <h3>Subprocesses</h3>
<p>You can also use subprocesses, created with &quot;subprocess&quot; in Mojo::IOLoop, to perform computationally expensive operations without blocking the event loop.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::IOLoop;
  # Operation that would block the event loop for 5 seconds
  get '/' =&gt; sub ($c) {
    Mojo::IOLoop-&gt;subprocess-&gt;run_p(sub {
      sleep 5;
      return '♥', 'Mojolicious';
    })-&gt;then(sub (@results) {
      $c-&gt;render(text =&gt; &quot;I $results[0] $results[1]!&quot;);
    })-&gt;catch(sub ($err) {
      $c-&gt;reply-&gt;exception($err);
    });
  };
  app-&gt;start;
</pre>
<p>The callback passed to &quot;run_p&quot; in Mojo::IOLoop::Subprocess will be executed in a child process, without blocking the event loop of the parent process. The results of the callback will then be shared between both processes, and the promise fulfilled or rejected in the parent process.</p> <h3>Exceptions in non-blocking operations</h3>
<p>Since timers and other non-blocking operations are running solely in the event loop, outside of the application, exceptions that get thrown in callbacks can't get caught and handled automatically. But you can handle them manually by subscribing to the event &quot;error&quot; in Mojo::Reactor or catching them inside the callback.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::IOLoop;
  # Forward error messages to the application log
  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;on(error =&gt; sub ($reactor, $err) {
    app-&gt;log-&gt;error($err);
  });
  # Exception only gets logged (and connection times out)
  get '/connection_times_out' =&gt; sub ($c) {
    Mojo::IOLoop-&gt;timer(2 =&gt; sub ($ioloop) {
      die 'This request will not be getting a response';
    });
  };
  # Exception gets caught and handled
  get '/catch_exception' =&gt; sub ($c) {
    Mojo::IOLoop-&gt;timer(2 =&gt; sub ($ioloop) {
      eval { die 'This request will be getting a response' };
      $c-&gt;reply-&gt;exception($@) if $@;
    });
  };
  app-&gt;start;
</pre>
<p>A default subscriber that turns all errors into warnings will usually be added by Mojo::IOLoop as a fallback.</p>

<pre>  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;unsubscribe('error');
</pre>
<p>During development or for applications where crashing is simply preferable, you can also make every exception that gets thrown in a callback fatal by removing all of its subscribers.</p> <h3>WebSocket web service</h3>
<p>The WebSocket protocol offers full bi-directional low-latency communication channels between clients and servers. Receive messages just by subscribing to events such as &quot;message&quot; in Mojo::Transaction::WebSocket with &quot;on&quot; in Mojolicious::Controller and return them with &quot;send&quot; in Mojolicious::Controller.</p>

<pre>  use Mojolicious::Lite -signatures;
  # Template with browser-side code
  get '/' =&gt; 'index';
  # WebSocket echo service
  websocket '/echo' =&gt; sub ($c) {
    # Opened
    $c-&gt;app-&gt;log-&gt;debug('WebSocket opened');
    # Increase inactivity timeout for connection a bit
    $c-&gt;inactivity_timeout(300);
    # Incoming message
    $c-&gt;on(message =&gt; sub ($c, $msg) {
      $c-&gt;send(&quot;echo: $msg&quot;);
    });
    # Closed
    $c-&gt;on(finish =&gt; sub ($c, $code, $reason = undef) {
      $c-&gt;app-&gt;log-&gt;debug(&quot;WebSocket closed with status $code&quot;);
    });
  };
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Echo&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;script&gt;
        const ws = new WebSocket('&lt;%= url_for('echo')-&gt;to_abs %&gt;');
        // Incoming messages
        ws.onmessage = function (event) {
          document.body.innerHTML += event.data + '&lt;br/&gt;';
        };
        // Outgoing messages
        ws.onopen = function (event) {
          window.setInterval(function () { ws.send('Hello Mojo!') }, 1000);
        };
      &lt;/script&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The event &quot;finish&quot; in Mojo::Transaction::WebSocket will be emitted right after the WebSocket connection has been closed.</p>

<pre>  $c-&gt;tx-&gt;with_compression;
</pre>
<p>You can activate &quot;permessage-deflate&quot; compression with &quot;with_compression&quot; in Mojo::Transaction::WebSocket, this can result in much better performance, but also increases memory usage by up to 300KiB per connection.</p>

<pre>  my $proto = $c-&gt;tx-&gt;with_protocols('v2.proto', 'v1.proto');
</pre>
<p>You can also use &quot;with_protocols&quot; in Mojo::Transaction::WebSocket to negotiate a subprotocol.</p> <h3>Server-Sent Events web service</h3>
<p>Server-Sent Events (SSE) is a special form of long polling where you can use &quot;write_sse&quot; in Mojolicious::Controller to directly send DOM events from servers to clients. It is uni-directional, that means you will have to use Ajax requests for sending data from clients to servers, the advantage however is low infrastructure requirements, since it reuses the HTTP protocol for transport.</p>

<pre>  use Mojolicious::Lite -signatures;
  # Template with browser-side code
  get '/' =&gt; 'index';
  # EventSource for log messages
  get '/events' =&gt; sub ($c) {
    # Increase inactivity timeout for connection a bit
    $c-&gt;inactivity_timeout(300);
    # Change content type and finalize response headers
    $c-&gt;write_sse;
    # Subscribe to &quot;message&quot; event and forward &quot;log&quot; events to browser
    my $cb = $c-&gt;app-&gt;log-&gt;on(message =&gt; sub ($log, $level, @lines) {
      $c-&gt;write_sse({type =&gt; 'log', text =&gt; &quot;[$level] @lines&quot;});
    });
    # Unsubscribe from &quot;message&quot; event again once we are done
    $c-&gt;on(finish =&gt; sub ($c) {
      $c-&gt;app-&gt;log-&gt;unsubscribe(message =&gt; $cb);
    });
  };
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;LiveLog&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;script&gt;
        const events = new EventSource('&lt;%= url_for 'events' %&gt;');
        // Subscribe to &quot;log&quot; event
        events.addEventListener('log', function (event) {
          document.body.innerHTML += event.data + '&lt;br/&gt;';
        }, false);
      &lt;/script&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The event &quot;message&quot; in Mojo::Log will be emitted for every new log message and the event &quot;finish&quot; in Mojo::Transaction right after the transaction has been finished.</p> <h3>Streaming multipart uploads</h3>
<p>Mojolicious contains a very sophisticated event system based on Mojo::EventEmitter, with ready-to-use events on almost all layers, and which can be combined to solve some of the hardest problems in web development.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Scalar::Util qw(weaken);
  # Intercept multipart uploads and log each chunk received
  hook after_build_tx =&gt; sub ($tx, $app) {
    # Subscribe to &quot;upgrade&quot; event to identify multipart uploads
    weaken $tx;
    $tx-&gt;req-&gt;content-&gt;on(upgrade =&gt; sub ($single, $multi) {
      return unless $tx-&gt;req-&gt;url-&gt;path-&gt;contains('/upload');
      # Subscribe to &quot;part&quot; event to find the right one
      $multi-&gt;on(part =&gt; sub ($multi, $single) {
        # Subscribe to &quot;body&quot; event of part to make sure we have all headers
        $single-&gt;on(body =&gt; sub ($single) {
          # Make sure we have the right part and replace &quot;read&quot; event
          return unless $single-&gt;headers-&gt;content_disposition =~ /example/;
          $single-&gt;unsubscribe('read')-&gt;on(read =&gt; sub ($single, $bytes) {
            # Log size of every chunk we receive
            $app-&gt;log-&gt;debug(length($bytes) . ' bytes uploaded');
          });
        });
      });
    });
  };
  # Upload form in DATA section
  get '/' =&gt; 'index';
  # Streaming multipart upload
  post '/upload' =&gt; {text =&gt; 'Upload was successful.'};
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Streaming multipart upload&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      %= form_for upload =&gt; (enctype =&gt; 'multipart/form-data') =&gt; begin
        %= file_field 'example'
        %= submit_button 'Upload'
      % end
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>More event loops</h3>
<p>Internally, the Mojo::IOLoop event loop can use multiple reactor backends, EV for example, will be automatically used if possible. Which in turn allows other event loops like AnyEvent to just work.</p>

<pre>  use Mojolicious::Lite -signatures;
  use EV;
  use AnyEvent;
  # Wait 3 seconds before rendering a response
  get '/' =&gt; sub ($c) {
    my $w;
    $w = AE::timer 3, 0, sub {
      $c-&gt;render(text =&gt; 'Delayed by 3 seconds!');
      undef $w;
    };
  };
  app-&gt;start;
</pre> <h2>USER AGENT</h2>
<p>When we say Mojolicious is a web framework we actually mean it, with Mojo::UserAgent there's a full featured HTTP and WebSocket user agent built right in.</p> <h3>REST web services</h3>
<p>Requests can be performed very comfortably with methods like &quot;get&quot; in Mojo::UserAgent, and always result in a Mojo::Transaction::HTTP object, which has many useful attributes and methods. You can check for connection errors with &quot;result&quot; in Mojo::Transaction, or access HTTP request and response information directly through &quot;req&quot; in Mojo::Transaction and &quot;res&quot; in Mojo::Transaction.</p>

<pre>  use Mojo::UserAgent;
  # Request a resource and make sure there were no connection errors
  my $ua = Mojo::UserAgent-&gt;new;
  my $tx = $ua-&gt;get('https://docs.mojolicious.org/Mojo' =&gt; {Accept =&gt; 'text/plain'});
  my $res = $tx-&gt;result;
  # Decide what to do with its representation
  if    ($res-&gt;is_success)  { say $res-&gt;body }
  elsif ($res-&gt;is_error)    { say $res-&gt;message }
  elsif ($res-&gt;code == 301) { say $res-&gt;headers-&gt;location }
  else                      { say 'Whatever...' }
</pre>
<p>While methods like &quot;is_success&quot; in Mojo::Message::Response and &quot;is_error&quot; in Mojo::Message::Response serve as building blocks for more sophisticated REST clients.</p> <h3>Web scraping</h3>
<p>Scraping information from websites has never been this much fun before. The built-in HTML/XML parser Mojo::DOM is accessible through &quot;dom&quot; in Mojo::Message and supports all CSS selectors that make sense for a standalone parser, it can be a very powerful tool especially for testing web application.</p>

<pre>  use Mojo::UserAgent;
  # Fetch website
  my $ua = Mojo::UserAgent-&gt;new;
  my $res = $ua-&gt;get('https://docs.mojolicious.org')-&gt;result;
  # Extract title
  say 'Title: ', $res-&gt;dom-&gt;at('head &gt; title')-&gt;text;
  # Extract headings
  $res-&gt;dom('h1, h2, h3')-&gt;each(sub ($dom, $i) {
    say 'Heading: ', $dom-&gt;all_text;
  });
  # Visit all nodes recursively to extract more than just text
  for my $n ($res-&gt;dom-&gt;descendant_nodes-&gt;each) {
    # Text or CDATA node
    print $n-&gt;content if $n-&gt;type eq 'text' || $n-&gt;type eq 'cdata';
    # Also include alternate text for images
    print $n-&gt;{alt} if $n-&gt;type eq 'tag' &amp;&amp; $n-&gt;tag eq 'img';
  }
</pre>
<p>For a full list of available CSS selectors see &quot;SELECTORS&quot; in Mojo::DOM::CSS.</p> <h3>JSON web services</h3>
<p>Most web services these days are based on the JSON data-interchange format. That's why Mojolicious comes with the possibly fastest pure-Perl implementation Mojo::JSON built right in, which is accessible through &quot;json&quot; in Mojo::Message.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::URL;
  # Fresh user agent
  my $ua = Mojo::UserAgent-&gt;new;
  # Search MetaCPAN for &quot;mojolicious&quot; and list latest releases
  my $url = Mojo::URL-&gt;new('http://fastapi.metacpan.org/v1/release/_search');
  $url-&gt;query({q =&gt; 'mojolicious', sort =&gt; 'date:desc'});
  for my $hit (@{$ua-&gt;get($url)-&gt;result-&gt;json-&gt;{hits}{hits}}) {
    say &quot;$hit-&gt;{_source}{name} ($hit-&gt;{_source}{author})&quot;;
  }
</pre> <h3>Basic authentication</h3>
<p>You can just add username and password to the URL, an &quot;Authorization&quot; header will be automatically generated.</p>

<pre>  use Mojo::UserAgent;
  my $ua = Mojo::UserAgent-&gt;new;
  say $ua-&gt;get('https://sri:secret@example.com/hideout')-&gt;result-&gt;body;
</pre>
<p>If you're using Mojo::URL to build the URL, be aware that the userinfo part will not be included if the object is stringified. You'll have to pass the object itself to Mojo::UserAgent or use &quot;to_unsafe_string&quot; in Mojo::URL.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::URL;
  my $ua  = Mojo::UserAgent-&gt;new;
  my $url = Mojo::URL-&gt;new('https://example.com/hideout')-&gt;userinfo('sri:secret');
  say $ua-&gt;get($url)-&gt;result-&gt;body;
</pre> <h3>Decorating follow-up requests</h3>
<p>Mojo::UserAgent can automatically follow redirects, the event &quot;start&quot; in Mojo::UserAgent allows you direct access to each transaction right after they have been initialized and before a connection gets associated with them.</p>

<pre>  use Mojo::UserAgent;
  # User agent following up to 10 redirects
  my $ua = Mojo::UserAgent-&gt;new(max_redirects =&gt; 10);
  # Add a witty header to every request
  $ua-&gt;on(start =&gt; sub ($ua, $tx) {
    $tx-&gt;req-&gt;headers-&gt;header('X-Bender' =&gt; 'Bite my shiny metal ass!');
    say 'Request: ', $tx-&gt;req-&gt;url-&gt;clone-&gt;to_abs;
  });
  # Request that will most likely get redirected
  say 'Title: ', $ua-&gt;get('google.com')-&gt;result-&gt;dom-&gt;at('head &gt; title')-&gt;text;
</pre>
<p>This even works for proxy &quot;CONNECT&quot; requests.</p> <h3>Content generators</h3>
<p>Content generators can be registered with &quot;add_generator&quot; in Mojo::UserAgent::Transactor to generate the same type of content repeatedly for multiple requests.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::Asset::File;
  # Add &quot;stream&quot; generator
  my $ua = Mojo::UserAgent-&gt;new;
  $ua-&gt;transactor-&gt;add_generator(stream =&gt; sub ($transactor, $tx, $path) {
    $tx-&gt;req-&gt;content-&gt;asset(Mojo::Asset::File-&gt;new(path =&gt; $path));
  });
  # Send multiple files streaming via PUT and POST
  $ua-&gt;put('http://example.com/upload'  =&gt; stream =&gt; '/home/sri/mojo.png');
  $ua-&gt;post('http://example.com/upload' =&gt; stream =&gt; '/home/sri/minion.png');
</pre>
<p>The &quot;json&quot;, &quot;form&quot; and &quot;multipart&quot; content generators are always available.</p>

<pre>  use Mojo::UserAgent;
  # Send &quot;application/json&quot; content via PATCH
  my $ua = Mojo::UserAgent-&gt;new;
  my $tx = $ua-&gt;patch('http://api.example.com' =&gt; json =&gt; {foo =&gt; 'bar'});
  # Send query parameters via GET
  my $tx2 = $ua-&gt;get('search.example.com' =&gt; form =&gt; {q =&gt; 'test'});
  # Send &quot;application/x-www-form-urlencoded&quot; content via POST
  my $tx3 = $ua-&gt;post('http://search.example.com' =&gt; form =&gt; {q =&gt; 'test'});
  # Send &quot;multipart/form-data&quot; content via PUT
  my $tx4 = $ua-&gt;put('upload.example.com' =&gt; form =&gt; {test =&gt; {content =&gt; 'Hello World!'}});
  # Send custom multipart content via PUT
  my $tx5 = $ua-&gt;put('api.example.com' =&gt; multipart =&gt; ['Hello', 'World!']);
</pre>
<p>For more information about available content generators see also &quot;tx&quot; in Mojo::UserAgent::Transactor.</p> <h3>Large file downloads</h3>
<p>When downloading large files with Mojo::UserAgent you don't have to worry about memory usage at all, because it will automatically stream everything above 250KiB into a temporary file, which can then be moved into a permanent file with &quot;save_to&quot; in Mojo::Message.</p>

<pre>  use Mojo::UserAgent;
  # Fetch the latest Mojolicious tarball
  my $ua = Mojo::UserAgent-&gt;new(max_redirects =&gt; 5);
  my $tx = $ua-&gt;get('https://www.github.com/mojolicious/mojo/tarball/main');
  $tx-&gt;result-&gt;save_to('mojo.tar.gz');
</pre>
<p>With &quot;download&quot; in Mojo::File you can also stream file downloads directly into the target file. This allows for interrupted downloads to be resumed at a later time.</p>

<pre>  use Mojo::File qw(path);
  # Download the latest Mojolicious tarball directly into a file
  path('/home/sri/mojo.tar.gz')-&gt;download('https://www.github.com/mojolicious/mojo/tarball/main');
</pre>
<p>To protect you from excessively large files there is also a limit of 2GiB by default, which you can tweak with the attribute &quot;max_response_size&quot; in Mojo::UserAgent.</p>

<pre>  # Increase limit to 10GiB
  $ua-&gt;max_response_size(10737418240);
</pre> <h3>Large file upload</h3>
<p>Uploading a large file is even easier.</p>

<pre>  use Mojo::UserAgent;
  # Upload file via POST and &quot;multipart/form-data&quot;
  my $ua = Mojo::UserAgent-&gt;new;
  $ua-&gt;post('example.com/upload' =&gt; form =&gt; {image =&gt; {file =&gt; '/home/sri/hello.png'}});
</pre>
<p>And once again you don't have to worry about memory usage, all data will be streamed directly from the file.</p> <h3>Streaming response</h3>
<p>Receiving a streaming response can be really tricky in most HTTP clients, but Mojo::UserAgent makes it actually easy.</p>

<pre>  use Mojo::UserAgent;
  # Accept responses of indefinite size
  my $ua = Mojo::UserAgent-&gt;new(max_response_size =&gt; 0);
  # Build a normal transaction
  my $tx = $ua-&gt;build_tx(GET =&gt; 'http://example.com');
  # Replace &quot;read&quot; events to disable default content parser
  $tx-&gt;res-&gt;content-&gt;unsubscribe('read')-&gt;on(read =&gt; sub ($content, $bytes) {
    say &quot;Streaming: $bytes&quot;;
  });
  # Process transaction
  $tx = $ua-&gt;start($tx);
</pre>
<p>The event &quot;read&quot; in Mojo::Content will be emitted for every chunk of data that is received, even chunked transfer encoding and gzip content encoding will be handled transparently if necessary.</p> <h3>Streaming request</h3>
<p>Sending a streaming request is almost just as easy.</p>

<pre>  use Mojo::UserAgent;
  # Build a normal transaction
  my $ua = Mojo::UserAgent-&gt;new;
  my $tx = $ua-&gt;build_tx(POST =&gt; 'http://example.com');
  # Prepare body
  my $body = 'Hello World!';
  $tx-&gt;req-&gt;headers-&gt;content_length(length $body);
  # Start writing directly with a drain callback
  my $drain = sub ($content) {
    my $chunk = substr $body, 0, 1, '';
    $content-&gt;write($chunk, length $body ? __SUB__ : undef);
  };
  $tx-&gt;req-&gt;content-&gt;$drain;
  # Process transaction
  $tx = $ua-&gt;start($tx);
</pre>
<p>The drain callback passed to &quot;write&quot; in Mojo::Content will be executed whenever the entire previous chunk of data has actually been written.</p> <h3>Non-blocking</h3>
<p>Mojo::UserAgent has been designed from the ground up to be non-blocking, the whole blocking API is just a simple convenience wrapper. Especially for high latency tasks like web crawling this can be extremely useful, because you can keep many concurrent connections active at the same time.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::IOLoop;
  # Concurrent non-blocking requests
  my $ua = Mojo::UserAgent-&gt;new;
  $ua-&gt;get('https://metacpan.org/search?q=mojo' =&gt; sub ($ua, $mojo) {
    say $mojo-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
  });
  $ua-&gt;get('https://metacpan.org/search?q=minion' =&gt; sub ($ua, $minion) {
    say $minion-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
  });
  # Start event loop if necessary
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>But don't try to open too many connections to one server at the same time, it might get overwhelmed. Better use a queue to process requests in smaller batches.</p>

<pre>  use Mojo::Promise;
  use Mojo::UserAgent;
  my @urls = (
    'https://docs.mojolicious.org/Mojo/DOM',  'https://docs.mojolicious.org/Mojo',
    'https://docs.mojolicious.org/Mojo/File', 'https://docs.mojolicious.org/Mojo/URL'
  );
  # User agent with a custom name, following up to 5 redirects
  my $ua = Mojo::UserAgent-&gt;new(max_redirects =&gt; 5);
  $ua-&gt;transactor-&gt;name('MyParallelCrawler 1.0');
  # Use a promise to keep the event loop running until we are done
  my $promise = Mojo::Promise-&gt;new;
  my $count = 0;
  my $fetch = sub {
    # Stop if there are no more URLs
    return unless my $url = shift @urls;
    # Fetch the next title
    $ua-&gt;get($url =&gt; sub ($ua, $tx) {
      say &quot;$url: &quot;, $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
      # Next request
      __SUB__-&gt;();
      $promise-&gt;resolve if --$count == 0;
    });
    $count++;
  };
  # Process two requests at a time
  $fetch-&gt;() for 1 .. 2;
  $promise-&gt;wait;
</pre>
<p>It is also strongly recommended to respect every sites &quot;robots.txt&quot; file as well as terms of service, and to wait a little before reopening connections to the same host, or the operators might be forced to block your access.</p> <h3>Concurrent blocking requests</h3>
<p>You might have seen &quot;wait&quot; in Mojo::Promise already in some examples above. It is used to make non-blocking operations portable, allowing them to work inside an already running event loop or start one on demand.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::Promise;
  # Synchronize non-blocking requests with promises
  my $ua = Mojo::UserAgent-&gt;new;
  my $mojo_promise   = $ua-&gt;get_p('https://metacpan.org/search?q=mojo');
  my $minion_promise = $ua-&gt;get_p('https://metacpan.org/search?q=minion');
  Mojo::Promise-&gt;all($mojo_promise, $minion_promise)-&gt;then(sub ($mojo, $minion) {
    say $mojo-&gt;[0]-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
    say $minion-&gt;[0]-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
  })-&gt;wait;
</pre> <h3>WebSockets</h3>
<p>WebSockets are not just for the server-side, you can use &quot;websocket_p&quot; in Mojo::UserAgent to open new connections, which are always non-blocking. The WebSocket handshake uses HTTP, and is a normal &quot;GET&quot; request with a few additional headers. It can even contain cookies, and is followed by a 101 response from the server, notifying our user agent that the connection has been established and it can start using the bi-directional WebSocket protocol.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::Promise;
  # Open WebSocket to echo service
  my $ua = Mojo::UserAgent-&gt;new;
  $ua-&gt;websocket_p('wss://ws.postman-echo.com/raw')-&gt;then(sub ($tx) {
    # Prepare a followup promise so we can wait for messages
    my $promise = Mojo::Promise-&gt;new;
    # Wait for WebSocket to be closed
    $tx-&gt;on(finish =&gt; sub ($tx, $code, $reason) {
      say &quot;WebSocket closed with status $code.&quot;;
      $promise-&gt;resolve;
    });
    # Close WebSocket after receiving one message
    $tx-&gt;on(message =&gt; sub ($tx, $msg) {
      say &quot;WebSocket message: $msg&quot;;
      $tx-&gt;finish;
    });
    # Send a message to the server
    $tx-&gt;send('Hi!');
    # Insert a new promise into the promise chain
    return $promise;
  })-&gt;catch(sub ($err) {
    # Handle failed WebSocket handshakes and other exceptions
    warn &quot;WebSocket error: $err&quot;;
  })-&gt;wait;
</pre> <h3>UNIX domain sockets</h3>
<p>Not just TCP/IP sockets are supported, but also UNIX domain sockets, which can have significant security and performance benefits when used for inter-process communication. Instead of &quot;http://&quot; and &quot;ws://&quot; you can use the &quot;http+unix://&quot; and &quot;ws+unix://&quot; schemes, and pass along a percent encoded path (&quot;/&quot; becomes %2F) instead of a hostname.</p>

<pre>  use Mojo::UserAgent;
  use Mojo::Promise;
  # GET request via UNIX domain socket &quot;/tmp/foo.sock&quot;
  my $ua = Mojo::UserAgent-&gt;new;
  say $ua-&gt;get('http+unix://%2Ftmp%2Ffoo.sock/index.html')-&gt;result-&gt;body;
  # GET request with HOST header via UNIX domain socket &quot;/tmp/bar.sock&quot;
  my $tx = $ua-&gt;get('http+unix://%2Ftmp%2Fbar.sock' =&gt; {Host =&gt; 'example.com'});
  say $tx-&gt;result-&gt;body;
  # WebSocket connection via UNIX domain socket &quot;/tmp/baz.sock&quot;
  $ua-&gt;websocket_p('ws+unix://%2Ftmp%2Fbaz.sock/echo')-&gt;then(sub ($tx) {
    my $promise = Mojo::Promise-&gt;new;
    $tx-&gt;on(finish =&gt; sub ($tx) { $promise-&gt;resolve });
    $tx-&gt;on(message =&gt; sub ($tx, $msg) {
      say &quot;WebSocket message: $msg&quot;;
      $tx-&gt;finish;
    });
    $tx-&gt;send('Hi!');
    return $promise;
  })-&gt;catch(sub ($err) {
    warn &quot;WebSocket error: $err&quot;;
  })-&gt;wait;
</pre>
<p>You can set the &quot;Host&quot; header manually to pass along a hostname.</p> <h3>Command line</h3>
<p>Don't you hate checking huge HTML files from the command line? Thanks to the command Mojolicious::Command::get that is about to change. You can just pick the parts that actually matter with the CSS selectors from Mojo::DOM and JSON Pointers from Mojo::JSON::Pointer.</p>

<pre>  $ mojo get https://mojolicious.org 'head &gt; title'
</pre>
<p>How about a list of all id attributes?</p>

<pre>  $ mojo get https://mojolicious.org '*' attr id
</pre>
<p>Or the text content of all heading tags?</p>

<pre>  $ mojo get https://mojolicious.org 'h1, h2, h3' text
</pre>
<p>Maybe just the text of the third heading?</p>

<pre>  $ mojo get https://mojolicious.org 'h1, h2, h3' 3 text
</pre>
<p>You can also extract all text from nested child elements.</p>

<pre>  $ mojo get https://mojolicious.org '#mojobar' all
</pre>
<p>The request can be customized as well.</p>

<pre>  $ mojo get -M POST -H 'X-Bender: Bite my shiny metal ass!' http://google.com
</pre>
<p>Store response data by redirecting &quot;STDOUT&quot;.</p>

<pre>  $ mojo get mojolicious.org &gt; example.html
</pre>
<p>Pass request data by redirecting &quot;STDIN&quot;.</p>

<pre>  $ mojo get -M PUT mojolicious.org &lt; example.html
</pre>
<p>Or use the output of another program.</p>

<pre>  $ echo 'Hello World' | mojo get -M PUT https://mojolicious.org
</pre>
<p>Submit forms as &quot;application/x-www-form-urlencoded&quot; content.</p>

<pre>  $ mojo get -M POST -f 'q=Mojo' -f 'size=5' https://metacpan.org/search
</pre>
<p>And upload files as &quot;multipart/form-data&quot; content.</p>

<pre>  $ mojo get -M POST -f 'upload=@example.html' mojolicious.org
</pre>
<p>You can follow redirects and view the headers for all messages.</p>

<pre>  $ mojo get -r -v http://google.com 'head &gt; title'
</pre>
<p>Extract just the information you really need from JSON data structures.</p>

<pre>  $ mojo get https://fastapi.metacpan.org/v1/author/SRI /name
</pre>
<p>This can be an invaluable tool for testing your applications.</p>

<pre>  $ ./myapp.pl get /welcome 'head &gt; title'
</pre> <h3>One-liners</h3>
<p>For quick hacks and especially testing, ojo one-liners are also a great choice.</p>

<pre>  $ perl -Mojo -E 'say g(&quot;mojolicious.org&quot;)-&gt;dom-&gt;at(&quot;title&quot;)-&gt;text'
</pre> <h2>APPLICATIONS</h2>
<p>Fun Mojolicious application hacks for all occasions.</p> <h3>Basic authentication</h3>
<p>Basic authentication data will be automatically extracted from the &quot;Authorization&quot; header.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::Util qw(secure_compare);
  get '/' =&gt; sub ($c) {
    # Check for username &quot;Bender&quot; and password &quot;rocks&quot;
    return $c-&gt;render(text =&gt; 'Hello Bender!') if secure_compare $c-&gt;req-&gt;url-&gt;to_abs-&gt;userinfo, 'Bender:rocks';
    # Require authentication
    $c-&gt;res-&gt;headers-&gt;www_authenticate('Basic');
    $c-&gt;render(text =&gt; 'Authentication required!', status =&gt; 401);
  };
  app-&gt;start;
</pre>
<p>This can be combined with TLS for a secure authentication mechanism.</p>

<pre>  $ ./myapp.pl daemon -l 'https://*:3000?cert=./server.crt&amp;key=./server.key'
</pre> <h3>Adding a configuration file</h3>
<p>Adding a configuration file to your application is as easy as adding a file to its home directory and loading the plugin Mojolicious::Plugin::Config. The default name is based on the value of &quot;moniker&quot; in Mojolicious (&quot;myapp&quot;), appended with a &quot;.conf&quot; extension (&quot;myapp.conf&quot;).</p>

<pre>  $ mkdir myapp
  $ cd myapp
  $ touch myapp.pl
  $ chmod 744 myapp.pl
  $ echo '{name =&gt; &quot;my Mojolicious application&quot;};' &gt; myapp.conf
</pre>
<p>Configuration files themselves are just Perl scripts that return a hash reference with configuration settings of your choice. All those settings are then available through the method &quot;config&quot; in Mojolicious and the helper &quot;config&quot; in Mojolicious::Plugin::DefaultHelpers.</p>

<pre>  use Mojolicious::Lite;
  plugin 'Config';
  my $name = app-&gt;config('name');
  app-&gt;log-&gt;debug(&quot;Welcome to $name&quot;);
  get '/' =&gt; 'with_config';
  app-&gt;start;
  __DATA__
  @@ with_config.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;&lt;%= config 'name' %&gt;&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;Welcome to &lt;%= config 'name' %&gt;&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>Alternatively you can also use configuration files in the JSON format with Mojolicious::Plugin::JSONConfig.</p> <h3>Adding a plugin to your application</h3>
<p>To organize your code better and to prevent helpers from cluttering your application, you can use application specific plugins.</p>

<pre>  $ mkdir -p lib/MyApp/Plugin
  $ touch lib/MyApp/Plugin/MyHelpers.pm
</pre>
<p>They work just like normal plugins and are also subclasses of Mojolicious::Plugin. Nested helpers with a prefix based on the plugin name are an easy way to avoid conflicts.</p>

<pre>  package MyApp::Plugin::MyHelpers;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  sub register ($self, $app, $conf) {
    $app-&gt;helper('my_helpers.render_with_header' =&gt; sub ($c, @args) {
      $c-&gt;res-&gt;headers-&gt;header('X-Mojo' =&gt; 'I &lt;3 Mojolicious!');
      $c-&gt;render(@args);
    });
  }
  1;
</pre>
<p>You can have as many application specific plugins as you like, the only difference to normal plugins is that you load them using their full class name.</p>

<pre>  use Mojolicious::Lite -signatures;
  use lib qw(lib);
  plugin 'MyApp::Plugin::MyHelpers';
  get '/' =&gt; sub ($c) {
    $c-&gt;my_helpers-&gt;render_with_header(text =&gt; 'I ♥ Mojolicious!');
  };
  app-&gt;start;
</pre>
<p>Of course these plugins can contain more than just helpers, take a look at &quot;PLUGINS&quot; in Mojolicious::Plugins for a few ideas.</p> <h3>Adding commands to Mojolicious</h3>
<p>By now you've probably used many of the built-in commands described in Mojolicious::Commands, but did you know that you can just add new ones and that they will be picked up automatically by the command line interface if they are placed in a directory from @INC?</p>

<pre>  package Mojolicious::Command::spy;
  use Mojo::Base 'Mojolicious::Command', -signatures;
  has description =&gt; 'Spy on application';
  has usage       =&gt; &quot;Usage: APPLICATION spy [TARGET]\n&quot;;
  sub run ($self, @args) {
    # Leak secret passphrases
    if ($args[0] eq 'secrets') { say for @{$self-&gt;app-&gt;secrets} }
    # Leak mode
    elsif ($args[0] eq 'mode') { say $self-&gt;app-&gt;mode }
  }
  1;
</pre>
<p>Command line arguments are passed right through and there are many useful attributes and methods in Mojolicious::Command that you can use or overload.</p>

<pre>  $ mojo spy secrets
  HelloWorld
  $ ./script/myapp spy secrets
  secr3t
</pre>
<p>And to make your commands application specific, just add a custom namespace to &quot;namespaces&quot; in Mojolicious::Commands and use a class name like &quot;MyApp::Command::spy&quot; instead of &quot;Mojolicious::Command::spy&quot;.</p>

<pre>  # Application
  package MyApp;
  use Mojo::Base 'Mojolicious', -signatures;
  sub startup ($self) {
    # Add another namespace to load commands from
    push @{$self-&gt;commands-&gt;namespaces}, 'MyApp::Command';
  }
  1;
</pre>
<p>The options &quot;-h&quot;/&quot;--help&quot;, &quot;--home&quot; and &quot;-m&quot;/&quot;--mode&quot; are handled automatically by Mojolicious::Commands and are shared by all commands.</p>

<pre>  $ ./script/myapp spy -m production mode
  production
</pre>
<p>For a full list of shared options see &quot;SYNOPSIS&quot; in Mojolicious::Commands.</p> <h3>Running code against your application</h3>
<p>Ever thought about running a quick one-liner against your Mojolicious application to test something? Thanks to the command Mojolicious::Command::eval you can do just that, the application object itself can be accessed via &quot;app&quot;.</p>

<pre>  $ mojo generate lite-app myapp.pl
  $ ./myapp.pl eval 'say for @{app-&gt;static-&gt;paths}'
  $ ./myapp.pl eval 'say for sort keys %{app-&gt;renderer-&gt;helpers}'
</pre>
<p>The &quot;verbose&quot; options will automatically print the return value or returned data structure to &quot;STDOUT&quot;.</p>

<pre>  $ ./myapp.pl eval -v 'app-&gt;static-&gt;paths-&gt;[0]'
  $ ./myapp.pl eval -V 'app-&gt;static-&gt;paths'
</pre> <h3>Making your application installable</h3>
<p>Ever thought about releasing your Mojolicious application to CPAN? It's actually much easier than you might think.</p>

<pre>  $ mojo generate app MyApp
  $ cd my_app
  $ mv public lib/MyApp/
  $ mv templates lib/MyApp/
</pre>
<p>The trick is to move the &quot;public&quot; and &quot;templates&quot; directories so they can get automatically installed with the modules. Additionally author commands from the &quot;Mojolicious::Command::Author&quot; namespace are not usually wanted by an installed application so they can be excluded.</p>

<pre>  # Application
  package MyApp;
  use Mojo::Base 'Mojolicious', -signatures;
  use Mojo::File qw(curfile);
  use Mojo::Home;
  # Every CPAN module needs a version
  our $VERSION = '1.0';
  sub startup ($self) {
    # Switch to installable home directory
    $self-&gt;home(Mojo::Home-&gt;new(curfile-&gt;sibling('MyApp')));
    # Switch to installable &quot;public&quot; directory
    $self-&gt;static-&gt;paths-&gt;[0] = $self-&gt;home-&gt;child('public');
    # Switch to installable &quot;templates&quot; directory
    $self-&gt;renderer-&gt;paths-&gt;[0] = $self-&gt;home-&gt;child('templates');
    # Exclude author commands
    $self-&gt;commands-&gt;namespaces(['Mojolicious::Command']);
    my $r = $self-&gt;routes;
    $r-&gt;get('/')-&gt;to('example#welcome');
  }
  1;
</pre>
<p>Finally there is just one small change to be made to the application script. The shebang line becomes the recommended &quot;#!perl&quot;, which the toolchain can rewrite to the proper shebang during installation.</p>

<pre>  #!perl
  use strict;
  use warnings;
  use Mojo::File qw(curfile);
  use lib curfile-&gt;dirname-&gt;sibling('lib')-&gt;to_string;
  use Mojolicious::Commands;
  # Start command line interface for application
  Mojolicious::Commands-&gt;start_app('MyApp');
</pre>
<p>That's really everything, now you can package your application like any other CPAN module.</p>

<pre>  $ ./script/my_app generate makefile
  $ perl Makefile.PL
  $ make test
  $ make manifest
  $ make dist
</pre>
<p>And if you have a PAUSE account (which can be requested at &lt;http://pause.perl.org&gt;) even upload it.</p>

<pre>  $ mojo cpanify -u USER -p PASS MyApp-0.01.tar.gz
</pre> <h3>Proxy</h3>
<p>While every Mojolicious application has the built-in user agent &quot;ua&quot; in Mojolicious::Plugin::DefaultHelpers for you to perform requests to backend web services, this is not always the most efficient solution. The specialized proxy helpers &quot;proxy-&gt;get_p&quot; in Mojolicious::Plugin::DefaultHelpers and &quot;proxy-&gt;start_p&quot; in Mojolicious::Plugin::DefaultHelpers can stream response content straight to the client, as soon as a new chunk of data is received from the backend web service. Additionally they will take care of removing hop-by-hop headers and protect you automatically from backpressure issues. Which can happen in situations where the connection to the backend web service is faster than the connection to the client and data forwarding needs to be throttled. And the best of all, everything happens non-blocking, that means your web server can process other requests concurrently while waiting for I/O.</p>

<pre>  use Mojolicious::Lite -signatures;
  # Just forward the response
  get '/' =&gt; sub ($c) {
    $c-&gt;proxy-&gt;get_p('https://mojolicious.org')-&gt;catch(sub ($err) {
      $c-&gt;log-&gt;error(&quot;Proxy error: $err&quot;);
      $c-&gt;render(text =&gt; 'Could not connect to backend web service!', status =&gt; 400);
    });
  };
  # Forward response and customize a few things
  get '/*docs' =&gt; sub ($c) {
    # Custom request
    my $tx = $c-&gt;ua-&gt;build_tx(GET =&gt; 'https://docs.mojolicious.org');
    my $docs = $c-&gt;param('docs');
    $tx-&gt;req-&gt;url-&gt;path(&quot;/$docs&quot;);
    $tx-&gt;req-&gt;headers-&gt;user_agent('MojoProxy/1.0');
    # Start non-blocking request
    $c-&gt;proxy-&gt;start_p($tx)-&gt;catch(sub ($err) {
      $c-&gt;log-&gt;error(&quot;Proxy error: $err&quot;);
      $c-&gt;render(text =&gt; 'Could not connect to backend web service!', status =&gt; 400);
    });
    # Custom response
    $tx-&gt;res-&gt;content-&gt;once(body =&gt; sub ($content) {
      $c-&gt;res-&gt;headers-&gt;server('MojoProxy/1.0');
    });
  };
  app-&gt;start;
</pre>
<p>All proxy helpers return a Mojo::Promise object, which should be used to handle connection errors to backend web services gracefully. And if you ever need to forward all headers from the client to the backend web service, make sure to use &quot;dehop&quot; in Mojo::Headers to remove all hop-by-hop headers.</p>

<pre>  # Clone and modify request headers
  my $headers = $c-&gt;req-&gt;headers-&gt;clone-&gt;dehop;
  $headers-&gt;accept('application/json');
  my $tx = $c-&gt;ua-&gt;build_tx(PUT =&gt; 'https://mojolicious.org' =&gt; $headers-&gt;to_hash);
</pre> <h3>Hello World</h3>
<p>If every byte matters this is the smallest &quot;Hello World&quot; application you can write with Mojolicious::Lite.</p>

<pre>  use Mojolicious::Lite;
  any {text =&gt; 'Hello World!'};
  app-&gt;start;
</pre>
<p>It works because all routes without a pattern default to &quot;/&quot; and automatic rendering kicks in even if no actual code gets executed by the router. The renderer just picks up the &quot;text&quot; value from the stash and generates a response.</p> <h3>Hello World one-liners</h3>
<p>The &quot;Hello World&quot; example above can get even a little bit shorter in an ojo one-liner.</p>

<pre>  $ perl -Mojo -E 'a({text =&gt; &quot;Hello World!&quot;})-&gt;start' daemon
</pre>
<p>And you can use all the commands from Mojolicious::Commands.</p>

<pre>  $ perl -Mojo -E 'a({text =&gt; &quot;Hello World!&quot;})-&gt;start' get -v /
</pre> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
