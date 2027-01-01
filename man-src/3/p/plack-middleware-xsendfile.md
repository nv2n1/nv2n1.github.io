---
title: "Plack::Middleware::XSendfile(3)"
name: "plack-middleware-xsendfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-xsendfile/"
description: "Plack::Middleware::XSendfile – Sets X-Sendfile (or a like) header for frontends"
---

<p>Plack::Middleware::XSendfile – Sets X-Sendfile (or a like) header for frontends</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "Plack::Middleware::XSendfile";</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This middleware is deprecated and will be removed in a future release, due to poor security design caused by the way configuration is passed via HTTP request headers. See &quot;SECURITY&quot;.</p>
<p>The simplest replacement is to set the appropriate header directly in your application when serving a file. For example, in a Mojolicious controller:</p>

<pre>  sub download {
      my $c = shift;
      $c-&gt;res-&gt;headers-&gt;header('X-Accel-Redirect' =&gt; '/path/to/document.pdf');
      $c-&gt;render(data =&gt; '', status =&gt; 200);
  }
</pre>
<p>If you need to handle this at the middleware layer instead to make it more transparent, you can replicate the behavior inline using Plack::Builder:</p>

<pre>  use Plack::Builder;
  use Plack::Util;
  use Scalar::Util qw(blessed);
  builder {
      enable sub {
          my $app = shift;
          sub {
              my $env = shift;
              my $res = $app-&gt;($env);
              Plack::Util::response_cb($res, sub {
                  my $res = shift;
                  my $body = $res-&gt;[2];
                  if (blessed($body) &amp;&amp; $body-&gt;can('path')) {
                      my $h = Plack::Util::headers($res-&gt;[1]);
                      $h-&gt;set('X-Sendfile' =&gt; $body-&gt;path);
                      $h-&gt;set('Content-Length', 0);
                      $res-&gt;[2] = [];
                  }
              });
          };
      };
      $app;
  };
</pre> <h2>DESCRIPTION</h2>
<p>When the body is a blessed reference with a &quot;path&quot; method, then the return value of that method is used to set the X-Sendfile header.</p>
<p>The body is set to an empty list, and the Content-Length header is set to 0.</p>
<p>If the X-Sendfile header is already set, then the body and Content-Length will be untouched.</p>
<p>You should use IO::File::WithPath or Plack::Util's &quot;set_io_path&quot; to add &quot;path&quot; method to an IO object in the body.</p>
<p>See &lt;https://www.nginx.com/resources/wiki/start/topics/examples/xsendfile&gt; for frontend configuration examples.</p>
<p>Plack::Middleware::XSendfile does not set the Content-Type header.</p> <h2>FRONTEND CONFIGURATION</h2> <h3>Nginx</h3>
<p>Nginx supports &quot;X-Accel-Redirect&quot;. Configure an internal location and pass the &quot;X-Accel-Mapping&quot; header to the backend so the middleware can rewrite filesystem paths into internal URLs:</p>

<pre>  location ~ /files/(.*) {
      internal;
      alias /var/www/$1;
  }
  location / {
      proxy_pass         http://127.0.0.1:5000/;
      proxy_set_header   X-Sendfile-Type     X-Accel-Redirect;
      proxy_set_header   X-Accel-Mapping     /var/www/=/files/;
  }
</pre>
<p>&quot;X-Accel-Mapping&quot; tells the middleware which filesystem prefix to replace and what internal URL prefix to use instead.</p> <h3>Apache</h3>
<p>Enable mod_xsendfile (&lt;https://tn123.org/mod_xsendfile/&gt;) and set the request header so the middleware activates:</p>

<pre>  RequestHeader Set X-Sendfile-Type X-Sendfile
  XSendFile on
</pre> <h3>lighttpd</h3>
<pre>  proxy-core.allow-x-sendfile = &quot;enable&quot;
  proxy-core.rewrite-request = (
      &quot;X-Sendfile-Type&quot; =&gt; (&quot;.*&quot; =&gt; &quot;X-Sendfile&quot;)
  )
</pre> <h2>SECURITY</h2>
<p>This middleware reads &quot;X-Sendfile-Type&quot; and &quot;X-Accel-Mapping&quot; from incoming request headers to determine how to serve files. It is therefore critical that these headers are set by the frontend proxy and cannot be supplied by untrusted clients; otherwise a client could influence which files the frontend serves.</p>
<p><b>The Plack backend must not be directly reachable by untrusted clients.</b></p>
<p>For each frontend, make sure <b>both</b> headers are explicitly set in the proxy configuration. &quot;proxy_set_header&quot; (nginx), &quot;RequestHeader Set&quot; (Apache), and &quot;proxy-core.rewrite-request&quot; (lighttpd) all overwrite any client-supplied values, which is why the examples above use those directives.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>variation</dt> 
<dd>The header tag to use. If unset, the environment key &quot;plack.xsendfile.type&quot; will be used, then the &quot;HTTP_X_SENDFILE_TYPE&quot; header. <p>Supported values are:</p> </dd>
</dl> <ul> <li>&quot;X-Accel-Redirect&quot;</li> <li>&quot;X-Lighttpd-Send-File&quot;</li> <li>&quot;X-Sendfile&quot;.</li>
</ul> <p>An unsupported value will log an error.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
