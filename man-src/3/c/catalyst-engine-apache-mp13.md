---
title: "Catalyst::Engine::Apache::MP13(3)"
name: "catalyst-engine-apache-mp13"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-engine-apache-mp13/"
description: "Catalyst::Engine::Apache::MP13 – Catalyst Apache mod_perl 1.3x Engine"
---

<p>Catalyst::Engine::Apache::MP13 – Catalyst Apache mod_perl 1.3x Engine</p> <h2>SYNOPSIS</h2>
<pre><code>    # Set up your Catalyst app as a mod_perl 1.3x application in httpd.conf
    &lt;Perl&gt;
        use lib qw( /var/www/MyApp/lib );
    &lt;/Perl&gt;
    # Preload your entire application
    PerlModule MyApp
    &lt;VirtualHost *&gt;
        ServerName   myapp.hostname.com
        DocumentRoot /var/www/MyApp/root
        &lt;Location /&gt;
            SetHandler       perl-script
            PerlHandler      MyApp
        &lt;/Location&gt;
        # you can also run your app in any non-root location
        &lt;Location /some/other/path&gt;
            SetHandler      perl-script
            PerlHandler     MyApp
        &lt;/Location&gt;
        # Make sure to let Apache handle your static files
        # (And remember to remove the Static::Simple plugin in production)
        &lt;Location /static&gt;
            SetHandler      default-handler
        &lt;/Location&gt;
    &lt;/VirtualHost&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is the Catalyst engine specialized for Apache mod_perl version 1.3x.</p> <h2>Apache::Registry</h2>
<p>While this method is not recommended, you can also run your Catalyst application via an Apache::Registry script.</p>
<p>httpd.conf:</p>

<pre>    PerlModule Apache::Registry
    Alias / /var/www/MyApp/script/myapp_registry.pl/
    &lt;Directory /var/www/MyApp/script&gt;
        Options +ExecCGI
    &lt;/Directory&gt;
    &lt;Location /&gt;
        SetHandler  perl-script
        PerlHandler Apache::Registry
    &lt;/Location&gt;
</pre>
<p>script/myapp_registry.pl (you will need to create this):</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use MyApp;
    MyApp-&gt;handle_request( Apache-&gt;request );
</pre> <h2>METHODS</h2> <h3>ok_constant</h3> <h2>OVERLOADED METHODS</h2>
<p>This class overloads some methods from &quot;Catalyst::Engine::Apache&quot;.</p> <h3>$c-&gt;engine-&gt;finalize_headers</h3> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Engine, Catalyst::Engine::Apache.</p> <h2>AUTHORS</h2>
<ul> <li>Sebastian Riedel &lt;sri@cpan.org&gt;</li> <li>Christian Hansen &lt;ch@ngmedia.com&gt;</li> <li>Andy Grundman &lt;andy@hybridized.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by The &quot;AUTHORS&quot;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
