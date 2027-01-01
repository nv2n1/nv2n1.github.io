---
title: "Mojolicious::Static(3)"
name: "mojolicious-static"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-static/"
description: "Mojolicious::Static – Serve static files"
---

<p>Mojolicious::Static – Serve static files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Static;
  my $static = Mojolicious::Static-&gt;new;
  push @{$static-&gt;classes}, 'MyApp::Controller::Foo';
  push @{$static-&gt;paths}, '/home/sri/public';</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Static is a static file server with &quot;Range&quot;, &quot;If-Modified-Since&quot; and &quot;If-None-Match&quot; support, based on RFC 7232 &lt;https://tools.ietf.org/html/rfc7232&gt; and RFC 7233 &lt;https://tools.ietf.org/html/rfc7233&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Static implements the following attributes.</p> <h3>asset_dir</h3>
<pre>  my $dir = $static-&gt;asset_dir;
  $static = $static-&gt;asset_dir('assets');
</pre>
<p>Subdirectory used for all static assets, defaults to &quot;assets&quot;.</p> <h3>classes</h3>
<pre>  my $classes = $static-&gt;classes;
  $static     = $static-&gt;classes(['main']);
</pre>
<p>Classes to use for finding files in &quot;DATA&quot; sections with Mojo::Loader, first one has the highest precedence, defaults to &quot;main&quot;. Only files with exactly one extension will be used, like &quot;index.html&quot;. Note that for files to be detected, these classes need to have already been loaded and added before &quot;warmup&quot; is called, which usually happens automatically during application startup.</p>

<pre>  # Add another class with static files in DATA section
  push @{$static-&gt;classes}, 'Mojolicious::Plugin::Fun';
  # Add another class with static files in DATA section and higher precedence
  unshift @{$static-&gt;classes}, 'Mojolicious::Plugin::MoreFun';
</pre> <h3>extra</h3>
<pre>  my $extra = $static-&gt;extra;
  $static   = $static-&gt;extra({'foo/bar.txt' =&gt; '/home/sri/myapp/bar.txt'});
</pre>
<p>Paths for extra files to be served from locations other than &quot;paths&quot;, such as the images used by the built-in exception and not found pages. Note that extra files are only served if no better alternative could be found in &quot;paths&quot; and &quot;classes&quot;.</p>

<pre>  # Remove built-in favicon
  delete $static-&gt;extra-&gt;{'favicon.ico'};
</pre> <h3>paths</h3>
<pre>  my $paths = $static-&gt;paths;
  $static   = $static-&gt;paths(['/home/sri/public']);
</pre>
<p>Directories to serve static files from, first one has the highest precedence.</p>

<pre>  # Add another &quot;public&quot; directory
  push @{$static-&gt;paths}, '/home/sri/public';
  # Add another &quot;public&quot; directory with higher precedence
  unshift @{$static-&gt;paths}, '/home/sri/themes/blue/public';
</pre> <h3>prefix</h3>
<pre>  my $prefix = $static-&gt;prefix;
  $static    = $static-&gt;prefix('/static');
</pre>
<p>Prefix to use for all static files, defaults to &quot;undef&quot;. This can be very useful for production deployments where the reverse proxy server should take over serving static files.</p> <h2>METHODS</h2>
<p>Mojolicious::Static inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>asset_path</h3>
<pre>  my $path = $static-&gt;asset_path('/app.js');
</pre>
<p>Get static asset path.</p> <h3>dispatch</h3>
<pre>  my $bool = $static-&gt;dispatch(Mojolicious::Controller-&gt;new);
</pre>
<p>Serve static file for Mojolicious::Controller object.</p> <h3>file</h3>
<pre>  my $asset = $static-&gt;file('images/logo.png');
  my $asset = $static-&gt;file('../lib/MyApp.pm');
</pre>
<p>Build Mojo::Asset::File or Mojo::Asset::Memory object for a file, relative to &quot;paths&quot; or from &quot;classes&quot;, or return &quot;undef&quot; if it doesn't exist. Note that this method uses a relative path, but does not protect from traversing to parent directories.</p>

<pre>  my $content = $static-&gt;file('foo/bar.html')-&gt;slurp;
</pre> <h3>file_path</h3>
<pre>  my $path = $static-&gt;file_path('/index.html');
</pre>
<p>Get static file path with &quot;prefix&quot; if it has been configured.</p> <h3>is_fresh</h3>
<pre>  my $bool = $static-&gt;is_fresh(Mojolicious::Controller-&gt;new, {etag =&gt; 'abc'});
  my $bool = $static-&gt;is_fresh(
    Mojolicious::Controller-&gt;new, {etag =&gt; 'W/&quot;def&quot;'});
</pre>
<p>Check freshness of request by comparing the &quot;If-None-Match&quot; and &quot;If-Modified-Since&quot; request headers to the &quot;ETag&quot; and &quot;Last-Modified&quot; response headers.</p>
<p>These options are currently available:</p>
<dl> 
<dt>etag</dt> 
<dd> <pre>  etag =&gt; 'abc'
  etag =&gt; 'W/&quot;abc&quot;'
    </pre> <p>Add &quot;ETag&quot; header before comparing.</p> </dd> 
<dt>last_modified</dt> 
<dd> <pre>  last_modified =&gt; $epoch
    </pre> <p>Add &quot;Last-Modified&quot; header before comparing.</p> </dd>
</dl> <h3>serve</h3>
<pre>  my $bool = $static-&gt;serve(Mojolicious::Controller-&gt;new, 'images/logo.png');
  my $bool = $static-&gt;serve(Mojolicious::Controller-&gt;new, '../lib/MyApp.pm');
</pre>
<p>Serve a specific file, relative to &quot;paths&quot; or from &quot;classes&quot;. Note that this method uses a relative path, but does not protect from traversing to parent directories.</p> <h3>serve_asset</h3>
<pre>  $static-&gt;serve_asset(Mojolicious::Controller-&gt;new, Mojo::Asset::File-&gt;new);
</pre>
<p>Serve a Mojo::Asset::File or Mojo::Asset::Memory object with &quot;Range&quot;, &quot;If-Modified-Since&quot; and &quot;If-None-Match&quot; support.</p> <h3>warmup</h3>
<pre>  $static-&gt;warmup();
</pre>
<p>Prepare static files from &quot;classes&quot; and static assets for future use.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
