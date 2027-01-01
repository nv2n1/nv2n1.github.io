---
title: "Plack::Middleware::Static(3)"
name: "plack-middleware-static"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-static/"
description: "Plack::Middleware::Static – serve static files with Plack"
---

<p>Plack::Middleware::Static – serve static files with Plack</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  builder {
      enable "Plack::Middleware::Static",
          path =&gt; qr{^/(images|js|css)/}, root =&gt; './htdocs/';
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This middleware allows your Plack-based application to serve static files.</p>
<p>Note that if you are building an app using Plack::App::URLMap, you should consider using Plack::App::File to serve static files instead. This makes the overall routing of your application simpler to understand.</p>
<p>With this middleware, if a static file exists for the requested path, it will be served. If it does not exist, by default this middleware returns a 404, but you can set the &quot;pass_through&quot; option to change this behavior.</p>
<p>If the requested document is not within the &quot;root&quot; or the file is there but not readable, this middleware will return a 403 Forbidden response.</p>
<p>The content type returned will be determined from the file extension by using Plack::MIME or using &quot;content_type&quot;.</p> <h2>CONFIGURATIONS</h2>
<dl> 
<dt>path, root</dt> 
<dd> <pre>  enable &quot;Plack::Middleware::Static&quot;,
      path =&gt; qr{^/static/}, root =&gt; 'htdocs/';
    </pre> <p>The &quot;path&quot; option specifies the URL pattern (regular expression) or a callback to match against requests. If the &lt;path&gt; option matches, the middleware looks in &quot;root&quot; to find the static files to serve. The default value of &quot;root&quot; is the current directory.</p> <p>This example configuration serves &quot;/static/foo.jpg&quot; from &quot;htdocs/static/foo.jpg&quot;. Note that the matched portion of the path, &quot;/static/&quot;, still appears in the locally mapped path under &quot;root&quot;. If you don't want this to happen, you can use a callback to munge the path as you match it:</p>  <pre>  enable &quot;Plack::Middleware::Static&quot;,
      path =&gt; sub { s!^/static/!! }, root =&gt; 'static-files/';
    </pre> <p>The callback should operate on $_ and return a true or false value. Any changes it makes to $_ are used when looking for the static file in the &quot;root&quot;.</p> <p>The configuration above serves &quot;/static/foo.png&quot; from &quot;static-files/foo.png&quot;, not &quot;static-files/static/foo.png&quot;. The callback specified in the &quot;path&quot; option matches against $_ munges this value using &quot;s///&quot;. The substitution operator returns the number of matches it made, so it will return true when the path matches &quot;^/static&quot;.</p> <p>For more complex static handling in the &quot;path&quot; callback, in addition to $_ being set the callback receives two arguments, &quot;PATH_INFO&quot; (same as $_) and $env.</p> <p>If you want to map multiple static directories from different roots, simply add this middleware multiple times with different configuration options.</p> </dd> 
<dt>pass_through</dt> 
<dd>When this option is set to a true value, then this middleware will never return a 404 if it cannot find a matching file. Instead, it will simply pass the request on to the application it is wrapping.</dd> 
<dt>content_type</dt> 
<dd>The &quot;content_type&quot; option can be used to provide access to a different MIME database than Plack::MIME. Plack::MIME works fast and good for a list of well known file endings, but if you need a more accurate content based checking you can use modules like File::MimeInfo or File::MMagic for example. The callback should work on $_[0] which is the filename of the file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno, Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::Middleware Plack::Builder</p>
