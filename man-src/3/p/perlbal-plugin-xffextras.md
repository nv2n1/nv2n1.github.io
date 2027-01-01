---
title: "Perlbal::Plugin::XFFExtras(3)"
name: "perlbal-plugin-xffextras"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-plugin-xffextras/"
description: "Perlbal::Plugin::XFFExtras – Perlbal plugin that can optionally add an X-Forwarded-Port and/or X-Forwarded-Proto header to reverse proxied requests."
---

<p>Perlbal::Plugin::XFFExtras – Perlbal plugin that can optionally add an X-Forwarded-Port and/or X-Forwarded-Proto header to reverse proxied requests.</p> <h2>SYNOPSIS</h2>
<pre><code>    # in perlbal.conf
    LOAD XFFExtra
    CREATE POOL web
        POOL web ADD 10.0.0.1:80
    CREATE SERVICE proxy
        SET role                        = reverse_proxy
        SET listen                      = 0.0.0.0:80
        SET pool                        = web
        SET plugins             = XFFExtras
        SET send_backend_port   = yes
        SET send_backend_proto  = yes
    ENABLE proxy</code></pre><h2>DESCRIPTION</h2>
<p>This plugin adds optional headers to be sent to backend servers in reverse proxy mode.</p> <h2>HEADERS</h2>
<ul> <li><b>X-Forwarded-Port</b> <p>This header will contain an integer value indicating the port that the peer connected to. This will correspond to the port number specified on the listen line of the perlbal service that initially handled the connection.</p> </li> <li><b>X-Forwarded-Proto</b> <p>This header will contain a string indicating the protocol the client connected to perlbal via. Currently this will be either 'http' or 'https'.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jonathan Steinert, &lt;hachi@kuiki.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 by Say Media Inc, &lt;cpan@saymedia.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
