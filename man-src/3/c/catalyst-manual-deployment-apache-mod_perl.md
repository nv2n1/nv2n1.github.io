---
title: "Catalyst::Manual::Deployment::Apache::mod_perl(3)"
name: "catalyst-manual-deployment-apache-mod_perl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-apache-mod_perl/"
description: "Catalyst::Manual::Deployment::Apache::mod_perl – Deploying Catalyst with mod_perl"
---

<p>Catalyst::Manual::Deployment::Apache::mod_perl – Deploying Catalyst with mod_perl</p> <h2>mod_perl Deployment</h2>
<p>The recommended method of deploying Catalyst applications is FastCGI. In many cases, mod_perl is not the best solution, but we'll list some pros and cons so you can decide for yourself.</p> <h3>Pros</h3>
<p><i>Speed</i></p>
<p>mod_perl is fast, and your entire app will be loaded in memory within each Apache process.</p>
<p><i>Shared memory for multiple apps</i></p>
<p>If you need to run several Catalyst apps on the same server, mod_perl will share the memory for common modules.</p> <h3>Cons</h3>
<p><i>Memory usage</i></p>
<p>Since your application is fully loaded in memory, every Apache process will be rather large. This means a large Apache process will be tied up while serving static files, large files, or dealing with slow clients. For this reason, it is best to run a two-tiered web architecture with a lightweight frontend server passing dynamic requests to a large backend mod_perl server.</p>
<p><i>Reloading</i></p>
<p>Any changes made to the code of your app require a full restart of Apache. Catalyst does not support Apache::Reload or StatINC. This is another good reason to run a frontend web server where you can set up an &quot;ErrorDocument 502&quot; page to report that your app is down for maintenance.</p>
<p>Cannot run multiple versions of the same app</p>
<p>It is not possible to run two different versions of the same application in the same Apache instance because the namespaces will collide.</p>
<p><i>Cannot run different versions of libraries</i></p>
<p>If you have two different applications which run on the same machine, and each application needs a different versions of a library, the only way to do this is to have per-vhost perl interpreters (with different library paths). This is entirely possible, but nullifies all the memory sharing benefits that you get from having multiple applications sharing the same interpreter.</p> <h2>Setup</h2>
<p>Now that we have that out of the way, let's talk about setting up mod_perl to run a Catalyst app.</p> <h3>2. Install Apache with mod_perl</h3>
<p>Both Apache 1.3 and Apache 2 are supported, although Apache 2 is highly recommended. With Apache 2, make sure you are using the prefork MPM and not the worker MPM. The reason for this is that many Perl modules are not thread-safe and may have problems running within the threaded worker environment. Catalyst is thread-safe however, so if you know what you're doing, you may be able to run using worker.</p>
<p>In Debian, the following commands should get you going.</p>

<pre>    apt-get install apache2-mpm-prefork
    apt-get install libapache2-mod-perl2
</pre> <h3>3. Configure your application</h3>
<p>Every Catalyst application will automagically become a mod_perl handler when run within mod_perl. This makes the configuration extremely easy. Here is a basic Apache 2 configuration.</p>

<pre>    PerlSwitches -I/var/www/MyApp/lib
    PerlModule MyApp
    &lt;Location /&gt;
        SetHandler          modperl
        PerlResponseHandler MyApp
    &lt;/Location&gt;
</pre>
<p>The most important line here is &quot;PerlModule MyApp&quot;. This causes mod_perl to preload your entire application into shared memory, including all of your controller, model, and view classes and configuration. If you have -Debug mode enabled, you will see the startup output scroll by when you first start Apache.</p>
<p>Also, there have been reports that the block above should instead be (but this has not been confirmed):</p>

<pre>    &lt;Perl&gt;
        use lib '/var/www/MyApp/lib';
        use MyApp;
    &lt;/Perl&gt;
    &lt;Location /&gt;
        SetHandler          modperl
        PerlResponseHandler MyApp
    &lt;/Location&gt;
</pre>
<p>For an example Apache 1.3 configuration, please see the documentation for Catalyst::Engine::Apache::MP13.</p> <h3>Test It</h3>
<p>That's it, your app is now a full-fledged mod_perl application! Try it out by going to http://your.server.com/.</p> <h2>Other Options</h2> <h3>Non-root location</h3>
<p>You may not always want to run your app at the root of your server or virtual host. In this case, it's a simple change to run at any non-root location of your choice.</p>

<pre>    &lt;Location /myapp&gt;
        SetHandler          modperl
        PerlResponseHandler MyApp
    &lt;/Location&gt;
</pre>
<p>When running this way, it is best to make use of the &quot;uri_for&quot; method in Catalyst for constructing correct links.</p> <h3>Static file handling</h3>
<p>Static files can be served directly by Apache for a performance boost.</p>

<pre>    DocumentRoot /var/www/MyApp/root
    &lt;Location /static&gt;
        SetHandler default-handler
    &lt;/Location&gt;
</pre>
<p>This will let all files within root/static be handled directly by Apache. In a two-tiered setup, the frontend server should handle static files. The configuration to do this on the frontend will vary.</p>
<p>Note the path of the application needs to be stated explicitly in the web server configuration for this recipes.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
