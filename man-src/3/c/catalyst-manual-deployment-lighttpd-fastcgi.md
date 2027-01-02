---
title: "Catalyst::Manual::Deployment::lighttpd::FastCGI(3)"
name: "catalyst-manual-deployment-lighttpd-fastcgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-lighttpd-fastcgi/"
description: "Catalyst::Manual::Deployment::lighttpd::FastCGI – Deploying Catalyst with lighttpd"
---

<p>Catalyst::Manual::Deployment::lighttpd::FastCGI – Deploying Catalyst with lighttpd</p> <h2>Lighttpd</h2>
<p>These configurations were tested with Lighttpd 1.4.7.</p> <h3>Standalone server mode</h3>
<pre>    server.document-root = &quot;/var/www/MyApp/root&quot;
    fastcgi.server = (
        &quot;&quot; =&gt; (
            &quot;MyApp&quot; =&gt; (
                &quot;socket&quot;      =&gt; &quot;/tmp/myapp.socket&quot;,
                &quot;check-local&quot; =&gt; &quot;disable&quot;
            )
        )
    )
</pre> <h3>Static mode</h3>
<pre>    server.document-root = &quot;/var/www/MyApp/root&quot;
    fastcgi.server = (
        &quot;&quot; =&gt; (
            &quot;MyApp&quot; =&gt; (
                &quot;socket&quot;       =&gt; &quot;/tmp/myapp.socket&quot;,
                &quot;check-local&quot;  =&gt; &quot;disable&quot;,
                &quot;bin-path&quot;     =&gt; &quot;/var/www/MyApp/script/myapp_fastcgi.pl&quot;,
                &quot;min-procs&quot;    =&gt; 2,
                &quot;max-procs&quot;    =&gt; 5,
                &quot;idle-timeout&quot; =&gt; 20
            )
        )
    )
</pre>
<p>Note that in newer versions of lighttpd, the min-procs and idle-timeout values are disabled. The above example would start 5 processes.</p> <h3>Non-root configuration</h3>
<p>You can also run your application at any non-root location with either of the above modes. Note the required mod_rewrite rule.</p>

<pre>    url.rewrite = ( &quot;myapp\$&quot; =&gt; &quot;myapp/&quot; )
    fastcgi.server = (
        &quot;/myapp&quot; =&gt; (
            &quot;MyApp&quot; =&gt; (
                # same as above
            )
        )
    )
</pre>
<p>For more information on using FastCGI under Lighttpd, visit &lt;https://redmine.lighttpd.net/projects/lighttpd/wiki/Docs_ModFastCGI&gt;</p> <h3>Static file handling</h3>
<p>Static files can be served directly by lighttpd for a performance boost.</p>

<pre>   $HTTP[&quot;url&quot;] !~ &quot;^/(?:img/|static/|css/|favicon.ico$)&quot; {
         fastcgi.server = (
             &quot;&quot; =&gt; (
                 &quot;MyApp&quot; =&gt; (
                     &quot;socket&quot;       =&gt; &quot;/tmp/myapp.socket&quot;,
                     &quot;check-local&quot;  =&gt; &quot;disable&quot;,
                 )
             )
         )
    }
</pre>
<p>This will serve everything in the &quot;img&quot;, &quot;static&quot;, and &quot;css&quot; directories statically, as well as the favicon file.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
