---
title: "Catalyst::Manual::Deployment::FastCGI(3)"
name: "catalyst-manual-deployment-fastcgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-fastcgi/"
description: "Catalyst::Manual::Deployment::FastCGI – Deploying Catalyst with FastCGI"
---

<p>Catalyst::Manual::Deployment::FastCGI – Deploying Catalyst with FastCGI</p> <h2>FastCGI Deployment</h2>
<p>FastCGI is a high-performance extension to CGI. It is suitable for production environments, and is the standard method for deploying Catalyst in shared hosting environments.</p> <h3>Pros</h3>
<p><i>Speed</i></p>
<p>FastCGI performs equally as well as mod_perl. Don't let the 'CGI' fool you; your app runs as multiple persistent processes ready to receive connections from the web server.</p>
<p><i>App Server</i></p>
<p>When using external FastCGI servers, your application runs as a standalone application server. It may be restarted independently from the web server. This allows for a more robust environment and faster reload times when pushing new app changes. The frontend server can even be configured to display a friendly &quot;down for maintenance&quot; page while the application is restarting.</p>
<p><i>Load-balancing</i></p>
<p>You can launch your application on multiple backend servers and allow the frontend web server to perform load-balancing among all of them. And of course, if one goes down, your app continues to run.</p>
<p><i>Multiple versions of the same app</i></p>
<p>Each FastCGI application is a separate process, so you can run different versions of the same app on a single server.</p>
<p><i>Can run with threaded Apache</i></p>
<p>Since your app is not running inside of Apache, the faster mpm_worker module can be used without worrying about the thread safety of your application.</p>
<p><i>Widely supported.</i></p>
<p>FastCGI is compatible with many server implementations, not just Apache.</p> <h3>Cons</h3>
<p>You may have to disable mod_deflate. If you experience page hangs with mod_fastcgi then remove deflate.load and deflate.conf from mods-enabled/</p>
<p><i>More complex environment</i></p>
<p>With FastCGI, there are more things to monitor and more processes running than when using mod_perl.</p> <h3>Standalone FastCGI Server</h3>
<p>In server mode the application runs as a standalone server and accepts connections from a web server. The application can be on the same machine as the web server, on a remote machine, or even on multiple remote machines. Advantages of this method include running the Catalyst application as a different user than the web server, and the ability to set up a scalable server farm.</p>
<p>To start your application in server mode, install the FCGI::ProcManager module and then use the included fastcgi.pl script.</p>

<pre>    $ script/myapp_fastcgi.pl -l /tmp/myapp.socket -n 5
</pre>
<p>Command line options for fastcgi.pl include:</p>

<pre>    -d -daemon     Daemonize the server.
    -p -pidfile    Write a pidfile with the pid of the process manager.
    -l -listen     Listen on a socket path, hostname:port, or :port.
    -n -nproc      The number of processes started to handle requests.
</pre>
<p>See below for the specific web server configurations for using the external server.</p> <h2>WEB SERVERS</h2>
<p>Any web server which supports FastCGI should work with Catalyst. Configuration recipes for well-known web servers are linked below, and we would welcome contributions from people deploying Catalyst on other web servers.</p> <h3>Apache</h3>
<p>Catalyst::Manual::Deployment::Apache::FastCGI</p> <h3>nginx</h3>
<p>Catalyst::Manual::Deployment::nginx::FastCGI</p> <h3>lighttpd</h3>
<p>Catalyst::Manual::Deployment::lighttpd::FastCGI</p> <h3>Microsoft IIS</h3>
<p>Catalyst::Manual::Deployment::IIS::FastCGI</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
