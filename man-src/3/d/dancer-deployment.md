---
title: "Dancer::Deployment(3)"
name: "dancer-deployment"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-deployment/"
description: "Dancer::Deployment – common ways to put your Dancer app into use"
---

<p>Dancer::Deployment – common ways to put your Dancer app into use</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>Dancer has been designed to be flexible, and this flexibility extends to your choices when deploying your Dancer app.</p> <h3>Running as a cgi-script (or fast-cgi) under Apache</h3>
<p>In providing ultimate flexibility in terms of deployment, your Dancer app can be run as a simple cgi-script out-of-the-box with no additional web server configuration needed. Your web server should recognize .cgi files and be able to serve Perl scripts. The Perl module Plack::Runner is required.</p>
<p>Start by adding the following to your apache configuration (httpd.conf or sites-available/*site*):</p>

<pre>    &lt;VirtualHost *:80&gt;
        ServerName www.example.com
        # /srv/www.example.com is the root of your
        # dancer application
        DocumentRoot /srv/www.example.com/public
        ServerAdmin you@example.com
        &lt;Directory &quot;/srv/www.example.com/public&quot;&gt;
           AllowOverride None
           Options +ExecCGI -MultiViews +SymLinksIfOwnerMatch
           Order allow,deny
           Allow from all
           AddHandler cgi-script .cgi
        &lt;/Directory&gt;
        ScriptAlias / /srv/www.example.com/public/dispatch.cgi/
        ErrorLog  /var/log/apache2/www.example.com-error.log
        CustomLog /var/log/apache2/www.example.com-access_log common
    &lt;/VirtualHost&gt;
</pre>
<p>Now you can access your dancer application URLs as if you were using the embedded web server.</p>

<pre>    http://localhost/
</pre>
<p>This option is a no-brainer, easy to setup, low maintenance but serves requests slower than all other options.</p>
<p>You can use the same technique to deploy with FastCGI, by just changing the lines:</p>

<pre>    AddHandler cgi-script .cgi
    
    ...
    
    ScriptAlias / /srv/www.example.com/public/dispatch.cgi
</pre>
<p>To:</p>

<pre>    AddHandler fastcgi-script .fcgi
    ...
    ScriptAlias / /srv/www.example.com/public/dispatch.fcgi
</pre> <h3>Running stand-alone</h3>
<p>At the simplest, your Dancer app can run standalone, operating as its own webserver using HTTP::Server::Simple::PSGI.</p>
<p>Simply fire up your app:</p>

<pre>    $ perl bin/app.pl
    &gt;&gt; Listening on 0.0.0.0:3000
    == Entering the dance floor ...
</pre>
<p>Point your browser at it, and away you go!</p>
<p>This option can be useful for small personal web apps or internal apps, but if you want to make your app available to the world, it probably won't suit you.</p>
<p><i>Running on Perl webservers with plackup</i></p>
<p>A number of Perl web servers supporting PSGI are available on cpan:</p>
<dl> 
<dt>Starman</dt> 
<dd>&quot;Starman&quot; is a high performance web server, with support for preforking, signals and more.</dd> 
<dt>Twiggy</dt> 
<dd>&quot;Twiggy&quot; is an &quot;AnyEvent&quot; web server, it's light and fast.</dd> 
<dt>Corona</dt> 
<dd>&quot;Corona&quot; is a &quot;Coro&quot; based web server. <p><b>WARNING</b>: &quot;Dancer&quot;'s use of global variables and &quot;Coro&quot;'s threaded behaviors can cause some unexpected behaviors. See this GitHub issue &lt;https://github.com/PerlDancer/Dancer/issues/929&gt; for more details. Unless you have really, really strongly compelling reasons to use Corona, consider using &quot;Twiggy&quot; or &quot;Starman&quot; instead.</p> </dd>
</dl>
<p>To start your application, just run plackup (see Plack and specific servers above for all available options):</p>

<pre>   $ plackup bin/app.pl
   $ plackup -E deployment -s Starman --workers=10 -p 5001 -a bin/app.pl
</pre>
<p>As you can see, the scaffolded Perl script for your app can be used as a PSGI startup file.</p>
<p>Enabling content compression</p>
<p>Content compression (gzip, deflate) can be easily enabled via a Plack middleware (see Plack#Plack::Middleware): Plack::Middleware::Deflater. It's a middleware to encode the response body in gzip or deflate, based on Accept-Encoding HTTP request header.</p>
<p>Enable it as you would enable any Plack middleware. First you need to install Plack::Middleware::Deflater, then in the configuration file (usually <i>environments/development.yml</i>), add these lines:</p>

<pre>  plack_middlewares:
    -
      - Plack::Middleware::Deflater
      - ...
</pre>
<p>These lines tell Dancer to add Plack::Middleware::Deflater to the list of middlewares to pass to Plack::Builder, when wrapping the Dancer app. The syntax is :</p>
<ul> <li>as key: the name of the Plack middleware to use</li> <li>as value: the options to pass it as a list. In our case, there is no option to specify to Plack::Middleware::Deflater, so we use an empty YAML list.</li>
</ul>
<p>To test if content compression works, trace the HTTP request and response before and after enabling this middleware. Among other things, you should notice that the response is gzip or deflate encoded, and contains a header &quot;Content-Encoding&quot; set to &quot;gzip&quot; or &quot;deflate&quot;</p>
<p><i>Hosting on DotCloud</i></p>
<p>The simplest way to achieve this is to push your main application directory to dotcloud with your &quot;bin/app.pl&quot; file copied to (or symlinked from) &quot;app.psgi&quot;.</p>
<p>Beware that the dotcloud service enforces one environment only, named &quot;deployment&quot;. So instead of having &quot;environments/development.yml&quot; or &quot;environments/production.yml&quot; you <i>must</i> have a file named &quot;environments/deployment.yml&quot;.</p>
<p>Also make sure that your &quot;Makefile.PL&quot; (or other dependency mechanism) includes both Dancer and Plack::Request.</p>
<p>The default in-memory session handler won't work, and instead you should switch to something persistent. Edit &quot;config.yml&quot; to change &quot;session: 'Simple'&quot; to (for example) &quot;session: 'YAML'&quot;.</p>
<p>In case you have issues with Template::Toolkit on Dotcloud</p>
<p>If you use the Template::Toolkit and its &quot;INCLUDE&quot; or &quot;PROCESS&quot; directives, you might need to add the search path of your view files to the config. This is probably going to be something like &quot;INCLUDE_PATH: '/home/dotcloud/current/views'&quot; in &quot;config.yml&quot;.</p>
<p>An alternative implementation is to use a variation of the above Plack::Builder template:</p>

<pre> use Plack::Builder;
 use Dancer ':syntax';
 use Dancer::Handler;
 use lib 'lib';
 my $app1 = sub {
     setting appdir =&gt; '/home/dotcloud/current';
     load_app &quot;My::App&quot;;
     Dancer::App-&gt;set_running_app(&quot;My::App&quot;);
     my $env = shift;
     Dancer::Handler-&gt;init_request_headers($env);
     my $req = Dancer::Request-&gt;new(env =&gt; $env);
     Dancer-&gt;dance($req);
 };
 builder {
     mount &quot;/app1&quot; =&gt; $app1;
 };
</pre>
<p>This also supports hosting multiple apps, but you probably also need to specify the specific Environment configuration to use in your application.</p>
<p>When mounting under a path on dotcloud, as in the above example, always create links using the uri_for() method for Dancer routes, and a &quot;uri_base&quot; variable for static content as shown in Dancer::Cookbook. This means whatever base path your app is mounted under, links and form submissions will continue to work.</p>
<p><i>Creating a service</i></p>
<p>You can turn your app into proper service running in background using one of the following examples:</p>
<p>Using Ubic</p>
<p>Ubic is a polymorphic service manager. You can use it to start and stop any services, automatically start them on reboots or daemon failures, and implement custom status checks.</p>
<p>A basic PSGI service description (usually in /etc/ubic/service/application):</p>

<pre>    use parent qw(Ubic::Service::Plack);
    __PACKAGE__-&gt;new(
        server =&gt; 'Starman',
        app =&gt; '/path/to/your/application/app.pl',
        port =&gt; 5000,
        user =&gt; 'www-data',
    );
</pre>
<p>Run &quot;ubic start application&quot; to start the service.</p>
<p>Using daemontools</p>
<p>daemontools is a collection of tools for managing UNIX services. You can use it to easily start/restart/stop services.</p>
<p>A basic script to start an application: (in /service/application/run)</p>

<pre>    #!/bin/sh
    # if your application is not installed in @INC path:
    export PERL5LIB='/path/to/your/application/lib'
    exec 2&gt;&amp;1 \
    /usr/local/bin/plackup -s Starman -a /path/to/your/application/app.pl -p 5000
</pre>
<p><i>Running stand-alone behind a proxy / load balancer</i></p>
<p>Another option would be to run your app stand-alone as described above, but then use a proxy or load balancer to accept incoming requests (on the standard port 80, say) and feed them to your Dancer app.</p>
<p>This could be achieved using various software; examples would include:</p>
<p>Using Apache's mod_proxy</p>
<p>You could set up a VirtualHost for your web app, and proxy all requests through to it:</p>

<pre>    &lt;VirtualHost mywebapp.example.com:80&gt;
    ProxyPass / http://localhost:3000/
    ProxyPassReverse / http://localhost:3000/
    &lt;/VirtualHost&gt;
</pre>
<p>Or, if you want your webapp to share an existing VirtualHost, you could have it under a specified dir:</p>

<pre>    ProxyPass /mywebapp/ http://localhost:3000/
    &lt;Location /mywebapp/&gt;
        RequestHeader set Request-Base /mywebapp
    &lt;/Location&gt;
</pre>
<p>HTTP header &quot;Request-Base&quot; is taken into account by Dancer, only when &quot;behind_proxy&quot; setting is set to true.</p>
<p>It is important for you to note that the Apache2 modules mod_headers, mod_proxy and mod_proxy_http must be enabled.</p>

<pre>    a2enmod headers
    a2enmod proxy
    a2enmod proxy_http
</pre>
<p>Note that Apache does not pass protocol information when proxying, so if needed then you will need to set it manually in your Apache config:</p>

<pre>    RequestHeader set X_FORWARDED_PROTO &quot;https&quot;
</pre>
<p>It is also important to set permissions for proxying for security purposes, below is an example.</p>

<pre>    &lt;Proxy *&gt;
      Order allow,deny
      Allow from all
    &lt;/Proxy&gt;
</pre>
<p>Using perlbal</p>
<p>&quot;Perlbal&quot; is a single-threaded event-based server written in Perl supporting HTTP load balancing, web serving, and a mix of the two, available from &lt;http://www.danga.com/perlbal/&gt;</p>
<p>It processes hundreds of millions of requests a day just for LiveJournal, Vox and TypePad and dozens of other &quot;Web 2.0&quot; applications.</p>
<p>It can also provide a management interface to let you see various information on requests handled etc.</p>
<p>It could easily be used to handle requests for your Dancer apps, too.</p>
<p>It can be easily installed from CPAN:</p>

<pre>    perl -MCPAN -e 'install Perlbal'
</pre>
<p>Once installed, you'll need to write a configuration file. See the examples provided with perlbal, but you'll probably want something like:</p>

<pre>    CREATE POOL my_dancers
    POOL my_dancers ADD 10.0.0.10:3030
    POOL my_dancers ADD 10.0.0.11:3030
    POOL my_dancers ADD 10.0.0.12:3030
    POOL my_dancers ADD 10.0.0.13:3030
    CREATE SERVICE my_webapp
    SET listen          = 0.0.0.0:80
    SET role            = reverse_proxy
    SET pool            = my_dancers
    SET persist_client  = on
    SET persist_backend = on
    SET verify_backend  = on
    ENABLE my_webapp
</pre>
<p>Using balance</p>
<p>&quot;balance&quot; is a simple load-balancer from Inlab Software, available from &lt;http://www.inlab.de/balance.html&gt;.</p>
<p>It could be used simply to hand requests to a standalone Dancer app. You could even run several instances of your Dancer app, on the same machine or on several machines, and use a machine running balance to distribute the requests between them, for some serious heavy traffic handling!</p>
<p>To listen on port 80, and send requests to a Dancer app on port 3000:</p>

<pre>    balance http localhost:3000
</pre>
<p>To listen on a specified IP only on port 80, and distribute requests between multiple Dancer apps on multiple other machines:</p>

<pre>    balance -b 10.0.0.1 80 10.0.0.2:3000 10.0.0.3:3000 10.0.0.4:3000
</pre>
<p>Using Lighttpd</p>
<p>You can use Lighttp's mod_proxy:</p>

<pre>    $HTTP[&quot;url&quot;] =~ &quot;/application&quot; {
        proxy.server = (
            &quot;/&quot; =&gt; (
                &quot;application&quot; =&gt; ( &quot;host&quot; =&gt; &quot;127.0.0.1&quot;, &quot;port&quot; =&gt; 3000 )
            )
        )
    }
</pre>
<p>This configuration will proxy all request to the <b>/application</b> path to the path <b>/</b> on localhost:3000.</p>
<p>Using Nginx</p>
<p>with Nginx:</p>

<pre>    upstream backendurl {
        server unix:THE_PATH_OF_YOUR_PLACKUP_SOCKET_HERE.sock;
    }
    server {
      listen       80;
      server_name YOUR_HOST_HERE;
      access_log /var/log/YOUR_ACCESS_LOG_HERE.log;
      error_log  /var/log/YOUR_ERROR_LOG_HERE.log info;
      root YOUR_ROOT_PROJECT/public;
      location / {
        try_files $uri @proxy;
        access_log off;
        expires max;
      }
      location @proxy {
            proxy_set_header Host $http_host;
            proxy_set_header X-Forwarded-Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_pass       http://backendurl;
      }
    }
</pre>
<p>You will need plackup to start a worker listening on a socket :</p>

<pre>    cd YOUR_PROJECT_PATH
    sudo -u www plackup -E production -s Starman --workers=2 -l THE_PATH_OF_YOUR_PLACKUP_SOCKET_HERE.sock -a bin/app.pl
</pre>
<p>A good way to start this is to use &quot;daemontools&quot; and place this line with all environments variables in the &quot;run&quot; file.</p>
<p>Using HAProxy</p>
<p>&quot;HAProxy&quot; is a reliable high-performance TCP/HTTP load balancer written in C available from &lt;http://haproxy.1wt.eu/&gt;.</p>
<p>Suppose we want to run an application at &quot;app.example.com:80&quot; and would to use two backends listen on hosts &quot;app-be1.example.com:3000&quot; and &quot;app-be2.example.com:3000&quot;.</p>
<p>Here is HAProxy configuration file (haproxy.conf):</p>

<pre>    global
        nbproc  1
        maxconn 4096
        user    nobody
        group   nobody
        # haproxy logs will be collected by syslog
        # syslog: unix socket path or tcp pair (ipaddress:port)
        log     /var/run/log local0
        daemon
        # enable compression (haproxy v1.5-dev13 and above required)
        tune.comp.maxlevel  5
    defaults
        log     global
        option  httpclose
        option  httplog
        option  dontlognull
        option  forwardfor
        option  abortonclose
        mode    http
        balance roundrobin
        retries 3
        timeout connect         5s
        timeout server          30s
        timeout client          30s
        timeout http-keep-alive 200m
        # enable compression (haproxy v1.5-dev13 and above required)
        compression algo gzip
        compression type text/html application/javascript text/css application/x-javascript text/javascript
    # application frontend (available at http://app.example.com)
    frontend app.example.com
        bind                  :80
        # modify request headers
        reqadd                X-Forwarded-Proto:\ http
        reqadd                X-Forwarded-Port:\ 80
        # modify response headers
        rspdel                ^Server:.*
        rspdel                ^X-Powered-By:.*
        rspadd                Server:\ Dethklok\ (Unix/0.2.3)
        rate-limit sessions   1024
        acl is-haproxy-stats  path_beg /stats
        # uncomment if you'd like to get haproxy usage statistics
        # use_backend haproxy   if is-haproxy-stats
        default_backend       dynamic
    # haproxy statistics (available at http://app.example.com/stats)
    backend haproxy
        stats uri             /stats
        stats refresh         180s
        stats realm           app.example.com\ haproxy\ statistics
        # change credentials
        stats auth            admin1:password1
        stats auth            admin2:password2
        stats hide-version
        stats show-legends
    # application backends
    backend dynamic
        # change path_info to check and value of the Host header sent to application server
        option httpchk HEAD / HTTP/1.1\r\nHost:\ app.example.com
        server app1 app-be1.example.com:3000 check inter 30s
        server app2 app-be2.example.com:3000 check inter 30s
</pre>
<p>We will need to start the workers on each backend of our application. This can be done by starman utility:</p>

<pre>    # on app-be1.example.com
    $ starman --workers=2 --listen :3000 /path/to/app.pl
    # on app-be2.example.com
    $ starman --workers=2 --listen :3000 /path/to/app.pl
</pre>
<p>Then start the haproxy itself:</p>

<pre>    # check the configuration..
    $ sudo haproxy -c -f haproxy.conf
    # now really start it..
    $ sudo haproxy -f haproxy.conf
</pre>
<p><i>Plackup Chef Cookbook</i></p>
<p>A psgi chef cookbook supporting Dancer (as well as <i>Catalyst</i>) written by Alexey Melezhik is available at &lt;http://community.opscode.com/cookbooks/psgi&gt;.</p> <h3>Running from Apache</h3>
<p>You can run your Dancer app from Apache using the following examples:</p>
<p><i>Running from Apache with Plack</i></p>
<p>You can run your app from Apache using PSGI (Plack), with a config like the following:</p>

<pre>    &lt;VirtualHost myapp.example.com&gt;
        ServerName www.myapp.example.com
        ServerAlias myapp.example.com
        DocumentRoot /websites/myapp.example.com
        &lt;Directory /websites/myapp.example.com&gt;
            AllowOverride None
            Order allow,deny
            Allow from all
        &lt;/Directory&gt;
        &lt;Location /&gt;
            SetHandler perl-script
            PerlResponseHandler Plack::Handler::Apache2
            PerlSetVar psgi_app /websites/myapp.example.com/app.pl
        &lt;/Location&gt;
        ErrorLog  /websites/myapp.example.com/logs/error_log
        CustomLog /websites/myapp.example.com/logs/access_log common
    &lt;/VirtualHost&gt;
</pre>
<p>To set the environment you want to use for your application (production or development), you can set it this way:</p>

<pre>    &lt;VirtualHost&gt;
        ...
        SetEnv DANCER_ENVIRONMENT &quot;production&quot;
        ...
    &lt;/VirtualHost&gt;
</pre>
<p><b>NOTE:</b> Only a single Dancer application can be deployed using the &quot;Plack::Handler::Apache2&quot; method. Multiple Dancer applications <b>will not work properly</b> (The routes will be mixed-up between the applications).</p>
<p>It's recommended to start each app with &quot;plackup&quot; using your favorite server (Starman, for example) and then put a web server (Apache, Nginx, Perlbal, etc.) as a frontend server for both apps using reverse proxy (HTTP based, no fastcgi).</p>
<p><i>Running from Apache under appdir</i></p>
<p>If you want to deploy multiple applications under the same VirtualHost, using one application per directory for example, you can do the following.</p>
<p>This example uses the FastCGI dispatcher that comes with Dancer, but you should be able to adapt this to use any other way of deployment described in this guide. The only purpose of this example is to show how to deploy multiple applications under the same base directory/virtualhost.</p>

<pre>    &lt;VirtualHost *:80&gt;
        ServerName localhost
        DocumentRoot &quot;/path/to/rootdir&quot;
        RewriteEngine On
        RewriteCond %{REQUEST_FILENAME} !-f
        &lt;Directory &quot;/path/to/rootdir&quot;&gt;
            AllowOverride None
            Options +ExecCGI -MultiViews +SymLinksIfOwnerMatch
            Order allow,deny
            Allow from all
            AddHandler fastcgi-script .fcgi
        &lt;/Directory&gt;
        RewriteRule /App1(.*)$ /App1/public/dispatch.fcgi$1 [QSA,L]
        RewriteRule /App2(.*)$ /App2/public/dispatch.fcgi$1 [QSA,L]
        ...
        RewriteRule /AppN(.*)$ /AppN/public/dispatch.fcgi$1 [QSA,L]
    &lt;/VirtualHost&gt;
</pre>
<p>Of course, if your Apache configuration allows that, you can put the RewriteRules in a .htaccess file directly within the application's directory, which lets you add a new application without changing the Apache configuration.</p> <h3>Running on lighttpd (CGI)</h3>
<p>To run as a CGI app on lighttpd, just create a soft link to the dispatch.cgi script (created when you run dancer -a MyApp) inside your system's cgi-bin folder. Make sure mod_cgi is enabled.</p>

<pre>    ln -s /path/to/MyApp/public/dispatch.cgi /usr/lib/cgi-bin/mycoolapp.cgi
</pre> <h3>Running on lighttpd (FastCGI)</h3>
<p>Make sure mod_fcgi is enabled. You also must have FCGI installed.</p>
<p>This example configuration uses TCP/IP:</p>

<pre>    $HTTP[&quot;url&quot;] == &quot;^/app&quot; {
        fastcgi.server += (
            &quot;/app&quot; =&gt; (
                &quot;&quot; =&gt; (
                    &quot;host&quot; =&gt; &quot;127.0.0.1&quot;,
                    &quot;port&quot; =&gt; &quot;5000&quot;,
                    &quot;check-local&quot; =&gt; &quot;disable&quot;,
                )
            )
        )
    }
</pre>
<p>Launch your application:</p>

<pre>    plackup -s FCGI --port 5000 bin/app.pl
</pre>
<p>This example configuration uses a socket:</p>

<pre>    $HTTP[&quot;url&quot;] =~ &quot;^/app&quot; {
        fastcgi.server += (
            &quot;/app&quot; =&gt; (
                &quot;&quot; =&gt; (
                    &quot;socket&quot; =&gt; &quot;/tmp/fcgi.sock&quot;,
                    &quot;check-local&quot; =&gt; &quot;disable&quot;,
                )
            )
        )
    }
</pre>
<p>Launch your application:</p>

<pre>    plackup -s FCGI --listen /tmp/fcgi.sock bin/app.pl
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
