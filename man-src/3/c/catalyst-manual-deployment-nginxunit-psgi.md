---
title: "Catalyst::Manual::Deployment::NGINXUnit::PSGI(3)"
name: "catalyst-manual-deployment-nginxunit-psgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-nginxunit-psgi/"
description: "Catalyst::Manual::Deployment::NGINXUnit::PSGI – Deploying Catalyst with NGINX Unit"
---

<p>Catalyst::Manual::Deployment::NGINXUnit::PSGI – Deploying Catalyst with NGINX Unit</p> <h2>NGINX Unit</h2>
<p>Catalyst runs under NGINX Unit &lt;https://unit.nginx.org&gt; using PSGI.</p> <h3>Configuration</h3>
<p>To configure a Catalyst app in NGINX Unit, upload a JSON configuration snippet via Unit's config API, available at an IP socket or a Unix domain socket (depending on Unit's startup settings):</p>

<pre>    # curl -X PUT --data-binary @config.json --unix-socket \
       /path/to/control.unit.sock http://localhost/config
</pre>
<p>A minimal configuration &lt;https://unit.nginx.org/configuration/#perl&gt; includes a listener and an application entity:</p>

<pre>    {
        &quot;listeners&quot;: {
            &quot;127.0.0.1:8080&quot;: {
                &quot;pass&quot;: &quot;applications/catalyst_app&quot;
            }
        },
        &quot;applications&quot;: {
            &quot;catalyst_app&quot;: {
                &quot;type&quot;: &quot;perl&quot;,
                &quot;script&quot;: &quot;/path/to/apps/myapp/myapp.psgi&quot;,
                &quot;user&quot;: &quot;catalyst_user&quot;,
                &quot;group&quot;: &quot;catalyst_group&quot;
            }
        }
    }
</pre>
<p>The &quot;script&quot; should point to your app's &quot;.psgi&quot; file; &quot;user&quot; and &quot;group&quot; should have appropriate access rights.</p>
<p>After a successful reconfiguration, you can manage your Catalyst app via the same config API.</p>

<p>Note: make sure the app's &quot;.psgi&quot; file includes the &quot;lib/&quot; directory:</p>
<pre>    use lib 'lib';
    use myapp;
</pre> <h2>MORE INFO</h2>
<p>For more information on NGINX Unit, visit: &lt;http://unit.nginx.org&gt;</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
