---
title: "Catalyst::Manual::Deployment::DevelopmentServer(3)"
name: "catalyst-manual-deployment-developmentserver"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-developmentserver/"
description: "Catalyst::Manual::DevelopmentServer – Development server deployment"
---

<p>Catalyst::Manual::DevelopmentServer – Development server deployment</p>
<p>The development server is a mini web server written in Perl. However, if you supply the &quot;-f&quot; option to the development server, it will load the higher performance Starman server, which can be used as an application server with a lightweight proxy web server at the front.</p> <h2>Setup</h2> <h3>Start up the development server</h3>
<pre>   script/myapp_server.pl -p 8080 -k -f --pidfile=/tmp/myapp.pid
</pre>
<p>You will probably want to write an init script to handle stop/starting the app using the pid file.</p> <h3>Configuring Apache</h3>
<p>Make sure mod_proxy is enabled and add:</p>

<pre>    # Serve static content directly
    DocumentRoot /var/www/MyApp/root
    Alias /static /var/www/MyApp/root/static
    ProxyRequests Off
    &lt;Proxy *&gt;
        Order deny,allow
        Allow from all
    &lt;/Proxy&gt;
    # Need to specifically stop these paths from being passed to proxy
    ProxyPass /static !
    ProxyPass /favicon.ico !
    ProxyPass / http://localhost:8080/
    ProxyPassReverse / http://localhost:8080/
    # This is optional if you'd like to show a custom error page
    # if the proxy is not available
    ErrorDocument 502 /static/error_pages/http502.html
</pre>
<p>You can wrap the above within a VirtualHost container if you want different apps served on the same host.</p> <h3>Other web servers</h3>
<p>The proxy configuration above can also be replicated with a different frontend server or proxy, such as varnish, nginx, or lighttpd.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
