---
title: "Dancer2::Manual::QuickStart(3)"
name: "dancer2-manual-quickstart"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-quickstart/"
description: "Dancer2::Manual::QuickStart – Quickly install Dancer2 and boostrap a new application"
---

<p>Dancer2::Manual::QuickStart – Quickly install Dancer2 and boostrap a new application</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Installing Dancer2</h2>
<p>Installation of Dancer2 is simple, either by using CPAN or your operating system's package manager.</p> <h3>Via CPAN</h3>
<p>Use your favorite method to install from CPAN:</p>

<pre>    sudo cpan install Dancer2
</pre>
<p>Or:</p>

<pre>    sudo cpanm Dancer2
</pre>
<p>(If you don't have root access, omit the 'sudo', and cpanminus will install Dancer2 and prereqs into <i>~/perl5</i>.)</p> <h3>Via OS Package Manager</h3>
<p>Dancer2 is also available as a package for a number of freely-available OSes, including most Linux distributions, FreeBSD, and OpenBSD.</p>
<p>On Debian/Ubuntu, you can install Dancer2 as such:</p>

<pre>    sudo apt install libdancer2-perl
</pre>
<p>For other popular operating systems (the use of sudo is implied if necessary):</p>

<pre>    # RedHat
    dnf install perl-Dancer2
    # MacPorts
    port install p5-dancer2
    # FreeBSD
    pkg install p5-Dancer2
    # OpenBSD
    pkg_add p5-Dancer2
    # NetBSD
    pkgin install p5-Dancer2
</pre>
<p>Do be aware, though, that distribution-packaged versions sometimes lag behind the most recent version on CPAN.</p> <h2>Bootstrapping a new Dancer2 application</h2>
<p>Create a web application using the &quot;dancer2&quot; script:</p>

<pre>    $ dancer2 gen -a MyApp &amp;&amp; cd MyApp
    + MyApp
    + MyApp/config.yml
    + MyApp/Makefile.PL
    + MyApp/MANIFEST.SKIP
    + MyApp/.dancer
    + MyApp/cpanfile
    + MyApp/bin
    + MyApp/bin/app.psgi
    + MyApp/environments
    + MyApp/environments/development.yml
    + MyApp/environments/production.yml
    + MyApp/lib
    + MyApp/lib/MyApp.pm
    + MyApp/public
    + MyApp/public/favicon.ico
    + MyApp/public/500.html
    + MyApp/public/dispatch.cgi
    + MyApp/public/404.html
    + MyApp/public/dispatch.fcgi
    + MyApp/public/css
    + MyApp/public/css/error.css
    + MyApp/public/css/style.css
    + MyApp/public/images
    + MyApp/public/images/perldancer.jpg
    + MyApp/public/images/perldancer-bg.jpg
    + MyApp/public/javascripts
    + MyApp/public/javascripts/jquery.js
    + MyApp/t
    + MyApp/t/001_base.t
    + MyApp/t/002_index_route.t
    + MyApp/views
    + MyApp/views/index.tt
    + MyApp/views/layouts
    + MyApp/views/layouts/main.tt
</pre>
<p>It creates a directory named after the name of the app, along with a configuration file, a views directory (where your templates and layouts will live), an environments directory (where environment-specific settings live), a module containing the actual guts of your application, and a script to start it. Finally, <i>.dancer</i> indicates the root directory of your app, making it easier for Dancer2 to determine the various paths it needs for finding resources and code within your application.</p>
<p>Because Dancer2 is a PSGI web application framework, you can use the &quot;plackup&quot; tool (provided by Plack) for launching the application:</p>

<pre>    plackup bin/app.psgi
</pre>
<p>View the web application at:</p>

<pre>    http://localhost:5000/
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
