---
title: "Catalyst::Engine::Apache2::MP19(3)"
name: "catalyst-engine-apache2-mp19"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-engine-apache2-mp19/"
description: "Catalyst::Engine::Apache2::MP19 – Catalyst Apache2 mod_perl 1.99x Engine"
---

<p>Catalyst::Engine::Apache2::MP19 – Catalyst Apache2 mod_perl 1.99x Engine</p> <h2>SYNOPSIS</h2>
<pre><code>    # Set up your Catalyst app as a mod_perl 1.99x application in httpd.conf
    PerlSwitches -I/var/www/MyApp/lib
    # Preload your entire application
    PerlModule MyApp
    &lt;VirtualHost *&gt;
        ServerName    myapp.hostname.com
        DocumentRoot  /var/www/MyApp/root
        &lt;Location /&gt;
            SetHandler          modperl
            PerlResponseHandler MyApp
        &lt;/Location&gt;
        # you can also run your app in any non-root location
        &lt;Location /some/other/path&gt;
            SetHandler          perl-script
            PerlResponseHandler MyApp
        &lt;/Location&gt;
        # Make sure to let Apache handle your static files
        # (It is not necessary to remove the Static::Simple plugin
        # in production; Apache will bypass Static::Simple if
        # configured in this way)
        &lt;Location /static&gt;
            SetHandler          default-handler
        &lt;/Location&gt;
        # If not running at a root location in a VirtualHost,
        # you'll probably need to set an Alias to the location
        # of your static files, and allow access to this location:
        Alias /myapp/static /filesystem/path/to/MyApp/root/static
        &lt;Directory /filesystem/path/to/MyApp/root/static&gt;
            allow from all
        &lt;/Directory&gt;
        &lt;Location /myapp/static&gt;
            SetHandler default-handler
        &lt;/Location&gt;
    &lt;/VirtualHost&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is the Catalyst engine specialized for Apache2 mod_perl version 1.99x.</p> <h2>WARNING</h2>
<p>mod_perl 1.99 was the beta version for mod_perl 2.0. Upgrading to 2.0 is strongly recommended.</p> <h2>CGI ISSUES</h2>
<p>In order to run Catalyst under mod_perl 1.99 you will need to downgrade CGI to version 3.07, as it has dropped support for 1.99 in later versions.</p> <h2>ModPerl::Registry</h2>
<p>While this method is not recommended, you can also run your Catalyst application via a ModPerl::Registry script.</p>
<p>httpd.conf:</p>

<pre>    PerlModule ModPerl::Registry
    Alias / /var/www/MyApp/script/myapp_registry.pl/
    &lt;Directory /var/www/MyApp/script&gt;
        Options +ExecCGI
    &lt;/Directory&gt;
    &lt;Location /&gt;
        SetHandler          perl-script
        PerlResponseHandler ModPerl::Registry
    &lt;/Location&gt;
</pre>
<p>script/myapp_registry.pl (you will need to create this):</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use MyApp;
    MyApp-&gt;handle_request( Apache::RequestUtil-&gt;request );
</pre> <h2>METHODS</h2> <h3>ok_constant</h3> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Engine, Catalyst::Engine::Apache2.</p> <h2>AUTHORS</h2>
<ul> <li>Sebastian Riedel &lt;sri@cpan.org&gt;</li> <li>Christian Hansen &lt;ch@ngmedia.com&gt;</li> <li>Andy Grundman &lt;andy@hybridized.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by The &quot;AUTHORS&quot;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
