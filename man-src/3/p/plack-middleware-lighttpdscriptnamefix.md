---
title: "Plack::Middleware::LighttpdScriptNameFix(3)"
name: "plack-middleware-lighttpdscriptnamefix"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-lighttpdscriptnamefix/"
description: "Plack::Middleware::LighttpdScriptNameFix – fixes wrong SCRIPT_NAME and PATH_INFO that lighttpd sets"
---

<p>Plack::Middleware::LighttpdScriptNameFix – fixes wrong SCRIPT_NAME and PATH_INFO that lighttpd sets</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your app.psgi
  use Plack::Builder;
  builder {
    enable "LighttpdScriptNameFix";
    $app;
  };
  # Or from the command line
  plackup -s FCGI -e 'enable "LighttpdScriptNameFix"' /path/to/app.psgi</code></pre><h2>DESCRIPTION</h2>
<p>This middleware fixes wrong &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot; set by lighttpd when you mount your app under the root path (&quot;/&quot;). If you use lighttpd 1.4.23 or later you can instead enable &quot;fix-root-scriptname&quot; flag inside &quot;fastcgi.server&quot; instead of using this middleware.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>script_name</dt> 
<dd>Even with &quot;fix-root-scriptname&quot;, lighttpd <i>still</i> sets weird &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot; if you mount your application at &quot;&quot; or something that ends with &quot;/&quot;. Setting &quot;script_name&quot; option tells the middleware how to reconstruct the new correct &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot;. <p>If you mount the app under &quot;/something/&quot;, you should set:</p>  <pre>  enable &quot;LighttpdScriptNameFix&quot;, script_name =&gt; &quot;/something&quot;;
    </pre> <p>and when a request for &quot;/something/a/b?param=1&quot; comes, &quot;SCRIPT_NAME&quot; becomes &quot;/something&quot; and &quot;PATH_INFO&quot; becomes &quot;/a/b&quot;.</p> <p>&quot;script_name&quot; option is set to empty by default, which means all the request path is set to &quot;PATH_INFO&quot; and it behaves like your fastcgi application is mounted in the root path.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Yury Zavarin</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Handler::FCGI &lt;http://github.com/plack/Plack/issues#issue/68&gt; &lt;https://redmine.lighttpd.net/issues/729&gt;</p>
