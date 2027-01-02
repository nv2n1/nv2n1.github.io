---
title: "Mojolicious::Plugin::AssetPack::Store(3)"
name: "mojolicious-plugin-assetpack-store"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-store/"
description: "Mojolicious::Plugin::AssetPack::Store – Storage for assets"
---

<p>Mojolicious::Plugin::AssetPack::Store – Storage for assets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Lite;
  # Load plugin and pipes in the right order
  plugin AssetPack =&gt; {pipes =&gt; \@pipes};
  # Change where assets can be found
  app-&gt;asset-&gt;store-&gt;paths([
    app-&gt;home-&gt;rel_file("some/directory"),
    "/some/other/directory",
  ]);
  # Change where assets are stored
  app-&gt;asset-&gt;store-&gt;paths-&gt;[0] = app-&gt;home-&gt;rel_file("some/directory");
  # Define asset
  app-&gt;asset-&gt;process($moniker =&gt; @assets);
  # Retrieve a Mojolicious::Plugin::AssetPack::Asset object
  my $asset = app-&gt;asset-&gt;store-&gt;asset("some/file.js");</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Store is an object to manage cached assets on disk.</p>
<p>The idea is that a Mojolicious::Plugin::AssetPack::Pipe object can store an asset after it is processed. This will speed up development, since only changed assets will be processed and it will also allow processing tools to be optional in production environment.</p>
<p>This module will document meta data about each asset which is saved to disk, so it can be looked up later as a unique item using &quot;load&quot;.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Plugin::AssetPack::Store inherits all attributes from Mojolicious::Static implements the following new ones.</p> <h3>asset_class</h3>
<pre>  $str = $self-&gt;asset_class;
  $self = $self-&gt;asset_class(&quot;Mojolicious::Plugin::AssetPack::Asset&quot;);
</pre>
<p>Holds the classname of which new assets will be constructed from.</p> <h3>default_headers</h3>
<pre>  $hash_ref = $self-&gt;default_headers;
  $self = $self-&gt;default_headers({&quot;Cache-Control&quot; =&gt; &quot;max-age=31536000&quot;});
</pre>
<p>Used to set headers used by &quot;serve_asset&quot;.</p> <h3>fallback_headers</h3>
<pre>  $hash_ref = $self-&gt;fallback_headers;
  $self = $self-&gt;fallback_headers({&quot;Cache-Control&quot; =&gt; &quot;max-age=300&quot;});
</pre>
<p>Used to set headers used by &quot;serve_fallback_for_assets&quot;.</p>
<p>This is currently an EXPERIMENTAL feature.</p> <h3>fallback_templates</h3>
<pre>  $hash_ref = $self-&gt;fallback_templates;
  $self = $self-&gt;fallback_templates-&gt;{&quot;css&quot;} = Mojo::Template-&gt;new;
</pre>
<p>Used to set up templates used by &quot;serve_fallback_for_assets&quot;.</p>
<p>This is currently an EXPERIMENTAL feature.</p> <h3>paths</h3>
<pre>  $paths = $self-&gt;paths;
  $self = $self-&gt;paths([$app-&gt;home-&gt;rel_file(&quot;assets&quot;)]);
</pre>
<p>See &quot;paths&quot; in Mojolicious::Static for details.</p> <h3>retry_delay</h3>
<pre>  my $delay = $self-&gt;retry_delay;
  $self     = $self-&gt;retry_delay(0.5);
</pre>
<p>Delay in seconds between download attempts for assets that need to be fetched, defaults to 3.</p> <h3>retries</h3>
<pre>  my $retries = $self-&gt;retries;
  $self       = $self-&gt;retries(5);
</pre>
<p>Number of times asset downloads will be attempted for assets that need to be fetched, defaults to 0.</p> <h3>ua</h3>
<pre>  $ua = $self-&gt;ua;
</pre>
<p>See &quot;ua&quot; in Mojolicious::Plugin::AssetPack.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::AssetPack::Store inherits all attributes from Mojolicious::Static implements the following new ones.</p> <h3>asset</h3>
<pre>  $asset = $self-&gt;asset($url, $paths);
</pre>
<p>Returns a Mojolicious::Plugin::AssetPack::Asset object or undef unless $url can be found in $paths. $paths default to &quot;paths&quot; in Mojolicious::Static. $paths and $url can be...</p>
<ul> <li>helper://some.mojo.helper/some_identifier?format=css <p>Will call a helper registered under the name &quot;csome.mojo.helper&quot;, with the query parameters as arguments. Example:</p>  <pre>  $output = $c-&gt;some-&gt;mojo-&gt;helper(some_identifier =&gt; {format =&gt; &quot;css&quot;});
    </pre> <p>$output can be a scalar containing the asset content or a hash-ref with arguments passed on to Mojolicious::Plugin::AssetPack::Asset. Note that &quot;format&quot; need to be present in the URL or the returning hash-ref for this to work.</p> <p>This feature is currently EXPERIMENTAL. Let me know if you use it/find it interesting.</p> </li> <li>http://example.com/foo/bar <p>An absolute URL will be downloaded from web, unless the host is &quot;local&quot;: &quot;local&quot; is a special host which will run the request through the current Mojolicious application.</p> </li> <li>foo/bar <p>An relative URL will be looked up using &quot;file&quot; in Mojolicious::Static.</p> </li>
</ul>
<p>Note that assets from web will be cached locally, which means that you need to delete the files on disk to download a new version.</p> <h3>load</h3>
<pre>  $bool = $self-&gt;load($asset, \%attr);
</pre>
<p>Used to load an existing asset from disk. %attr will override the way an asset is looked up. The example below will ignore minified and rather use the value from %attr:</p>

<pre>  $bool = $self-&gt;load($asset, {minified =&gt; $bool});
</pre> <h3>persist</h3>
<pre>  $self = $self-&gt;persist;
</pre>
<p>Used to save the internal state of the store to disk.</p>
<p>This method is EXPERIMENTAL, and may change without warning.</p> <h3>save</h3>
<pre>  $bool = $self-&gt;save($asset, \%attr);
</pre>
<p>Used to save an asset to disk. %attr are usually the same as &quot;TO_JSON&quot; in Mojolicious::Plugin::AssetPack::Asset and used to document metadata about the $asset so it can be looked up using &quot;load&quot;.</p> <h3>serve_asset</h3>
<pre>  $self = $self-&gt;serve_asset($c, $asset);
</pre>
<p>Override &quot;serve_asset&quot; in Mojolicious::Static with the functionality to set response headers first, from &quot;default_headers&quot;.</p>
<p>Will call &quot;render&quot; in Mojolicious::Plugin::AssetPack::Asset if available, after setting Content-Type header and other &quot;default_headers&quot;.</p> <h3>serve_fallback_for_assets</h3>
<pre>  $self = $self-&gt;serve_fallback_for_assets($c, $topic, $assets);
</pre>
<p>Used to serve a fallback response for given $topic and a Mojo::Collection of &quot;Mojolicious::Plugin::AssetPack::Asset&quot; objects.</p>
<p>Will set the headers in &quot;fallback_headers&quot; and then either render either a template matching the extension from $topic from &quot;fallback_templates&quot;, a 302 redirect to the actual asset, or a 404 Not Found.</p>
<p>This is currently an EXPERIMENTAL feature.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
