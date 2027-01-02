---
title: "Dancer2::Manual::Deployment(3)"
name: "dancer2-manual-deployment"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-deployment/"
description: "Dancer2::Manual::Deployment – A non-exhaustive guide to put your Dancer2 app into production"
---

<p>Dancer2::Manual::Deployment – A non-exhaustive guide to put your Dancer2 app into production</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Dancer2 Deployment Guide</h2>
<p>Deploying a Dancer2 application involves choosing the right method for running your app in production. This guide walks you through the most common deployment options, from using the development web server to setting up robust production configurations.</p> <h2>Stand-Alone Development Server</h2>
<p>Dancer2 applications come with a built-in development server that is useful for local testing and debugging. This server is not suitable for production environments due to its lack of performance optimizations and scalability.</p> <h3>Running the Stand-Alone Server with &quot;plackup&quot;</h3>
<p>To start your application with the built-in development server, run the following command from the directory containing your application:</p>

<pre>    plackup -r bin/app.psgi
</pre>
<p>The &quot;-r&quot; flag enables live reloading of the application code, which is handy during development.</p>
<p>For a quick test, navigate to &lt;http://localhost:5000&gt; in your browser. This method is great for development but should not be used in production.</p>
<p><i>Auto reloading with plackup and Shotgun</i></p>
<p>There may be circumstances where Plack's built-in reloader won't work for you, be it for the way it looks for changes, or because there are many directories you need to monitor, or you want to reload the application any time one of the modules in Perl's <i>lib/</i> path changes. Plack::Loader::Shotgun makes this easy by recompiling the application on every request.</p>
<p>To use Shotgun, specify it using the loader argument to &quot;plackup (-L)&quot;:</p>

<pre>    plackup -L Shotgun bin/app.psgi
</pre>
<p>The Shotgun, while effective, can quickly cause you performance issues, even during the development phase of your application. As the number of plugins you use in your application grows, as the number of static resources (images, etc.) grows, the more requests your server process needs to handle. Since each request recompiles the application, even simple page refreshes can get unbearably slow over time. Use with caution.</p>
<p>You can bypass Shotgun's auto-reloading of specific modules with the &quot;-M&quot; switch:</p>

<pre>    plackup -L Shotgun -M&lt;MyApp::Foo&gt; -M&lt;MyApp::Bar&gt; bin/app.psgi
</pre>
<p>On Windows, the Shotgun loader is known to cause huge memory leaks in a fork-emulation layer. If you are aware of this and still want to run the loader, please use the following command:</p>

<pre>    PLACK_SHOTGUN_MEMORY_LEAK=1 plackup -L Shotgun bin\app.psgi
</pre>
<p><b>Please note:</b> if you are using Dancer 2's asynchronous capabilities, using Shotgun will kill Twiggy. If you need async processing, consider an alternative to Shotgun.</p> <h2>Running a PSGI-Based Web Server</h2>
<p>For production environments, use a PSGI-compatible web server. These servers provide improved performance, scalability, and better resource management.</p> <h3>Using &quot;plackup&quot;</h3>
<p>You can use &quot;plackup&quot; in production by configuring it to run without live reloading and with proper performance settings:</p>

<pre>    plackup -E production --host 0.0.0.0 --port 5000 bin/app.psgi
</pre>
<p>This approach is simple but lacks advanced features like process management and load balancing.</p> <h3>Using Starman</h3>
<p>Starman is a high-performance, pre-forking PSGI server for Perl applications. It is designed for production environments.</p>
<p>To run your app with Starman:</p>

<pre>    plackup -s Starman --workers 5 --port 5000 bin/app.psgi
</pre>
<p>The &quot;--workers&quot; flag specifies the number of worker processes to handle requests. Adjust this based on your server's resources.</p> <h3>Using Gazelle</h3>
<p>Gazelle &lt;https://metacpan.org/pod/Gazelle&gt; is another PSGI server that focuses on long-lived connections and minimal overhead.</p>
<p>Run your app with Gazelle like this:</p>

<pre>    plackup -s Gazelle -p 5000 bin/app.psgi
</pre>
<p>Gazelle provides options for optimizing keep-alive connections and handling large numbers of requests efficiently.</p> <h3>Using Server::Starter for Zero-Downtime Deployments</h3>
<p>Server::Starter provides you with a superdaemon and instance script for managing PSGI-based Perl application servers. The superdaemon is responsible for starting new processes and shutting down old ones. It provides hot-deployment capability by watching for restart requests and ensuring new processes successfully start up before terminating the old processes. <i>start_server</i> is the command-line program that allows you to interact with the superdaemon.</p>
<p>You can manage most PSGI-based app server with <i>start_server</i>:</p>

<pre>    start_server --port 5000  -- plackup -s Gazelle -a app.psgi
</pre> <h3>Using uWSGI</h3>
<p>uWSGI &lt;https://uwsgi-docs.readthedocs.io/en/latest/&gt; is a robust application server that supports PSGI. It is written in C and provides excellent performance.</p>
<p>For configuring uWSGI with a Dancer2 application, refer to the official documentation: &lt;https://uwsgi-docs.readthedocs.io/en/latest/Perl.html&gt;.</p>
<p>A basic configuration might look like this:</p>

<pre>    uwsgi --http :5000 --plugin psgi --psgi bin/app.psgi
</pre>
<p>uWSGI is powerful and supports features like process management, load balancing, and integration with NGINX.</p> <h2>Running Behind a Reverse Proxy</h2>
<p>Using another webserver like NGINX to reverse proxy your application can improve the scalability and security of your application. A reverse proxy handles incoming requests, forwards them to your PSGI server, and manages features like SSL termination and caching. Reverse proxies can help improve the performance of your applications by serving static content more efficiently than your application can.</p>
<p>When running your Dancer2 application behind a reverse proxy, make sure to set the &quot;behind_proxy&quot; configuration setting to make sure all URLs and headers are set properly:</p>

<pre>    behind_proxy: 1
</pre>
<p>For more information, see the configuration guide.</p> <h3>Example: Using NGINX with Starman</h3>
<p>Here’s a basic NGINX configuration for a Dancer2 app running on Starman:</p>

<pre>    server {
        listen 80;
        server_name example.com;
        location / {
            proxy_pass http://127.0.0.1:5000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        }
    }
</pre>
<p>Start NGINX and Starman, and your app will be accessible through the proxy.</p> <h3>Example: Using NGINX with uWSGI</h3>
<p>For uWSGI, the NGINX configuration looks like this:</p>

<pre>    server {
        listen 80;
        server_name example.com;
        location / {
            include uwsgi_params;
            uwsgi_pass 127.0.0.1:5000;
        }
    }
</pre>
<p>This setup routes requests from NGINX to your uWSGI server.</p> <h2>Running Through CGI/FastCGI</h2>
<p>While PSGI servers are recommended, Dancer2 can also run through CGI or FastCGI, typically with Apache.</p> <h3>Running as a CGI Script</h3>
<p>In a CGI setup, requests are processed one at a time, making it unsuitable for high-traffic environments; a new instance of your application is compiled and served on every request. To enable CGI:</p>
<dl> 
<dt>1. Place your &quot;app.psgi&quot; file in a directory accessible to your Apache server.</dt> 
 
<dt>2. Configure Apache to execute the PSGI script as a CGI:</dt> 

</dl>

<pre>    &lt;VirtualHost *:80&gt;
        ServerName example.com
        DocumentRoot /path/to/your/app/public
        ScriptAlias / /path/to/your/app/bin/app.psgi
    &lt;/VirtualHost&gt;
</pre> <h3>Running as a FastCGI Script</h3>
<p>FastCGI is a more efficient alternative to CGI. Install a PSGI-to-FastCGI adapter like &quot;FCGI::PSGI&quot; and configure Apache:</p>

<pre>    &lt;VirtualHost *:80&gt;
        ServerName example.com
        DocumentRoot /path/to/your/app/public
        &lt;Location /&gt;
            SetHandler fcgid-script
            Options +ExecCGI
            FCGIWrapper /path/to/your/app/bin/app.psgi
        &lt;/Location&gt;
    &lt;/VirtualHost&gt;
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
