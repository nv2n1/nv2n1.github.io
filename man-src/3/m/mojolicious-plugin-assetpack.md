---
title: "Mojolicious::Plugin::AssetPack(3)"
name: "mojolicious-plugin-assetpack"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack/"
description: "Mojolicious::Plugin::AssetPack – Compress and convert CSS, Less, Sass, JavaScript and CoffeeScript files"
---

<p>Mojolicious::Plugin::AssetPack – Compress and convert CSS, Less, Sass, JavaScript and CoffeeScript files</p> <h2>SYNOPSIS</h2>
<h3>Application</h3><pre><code>  use Mojolicious::Lite;
  # Load plugin and pipes in the right order
  plugin AssetPack =&gt; {pipes =&gt; [qw(Less Sass Css CoffeeScript Riotjs JavaScript Combine)]};
  # define asset
  app-&gt;asset-&gt;process(
    # virtual name of the asset
    "app.css" =&gt; (
      # source files used to create the asset
      "sass/bar.scss",
      "https://github.com/Dogfalo/materialize/blob/master/sass/materialize.scss",
    )
  );</code></pre><h3>Template</h3><pre><code>  &lt;html&gt;
    &lt;head&gt;
      %= asset "app.css"
    &lt;/head&gt;
    &lt;body&gt;&lt;%= content %&gt;&lt;/body&gt;
  &lt;/html&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack is a Mojolicious plugin for processing static assets. The idea is that JavaScript and CSS files should be served as one minified file to save bandwidth and roundtrip time to the server.</p>
<p>There are many external tools for doing this, but integrating them with Mojolicious can be a struggle: You want to serve the source files directly while developing, but a minified version in production. This assetpack plugin will handle all of that automatically for you.</p>
<p>Your application creates and refers to an asset by its topic (virtual asset name). The process of building actual assets from their components is delegated to &quot;pipe objects&quot;.</p> <h2>GUIDES</h2>
<dl> 
<dt>Mojolicious::Plugin::AssetPack::Guides::Tutorial</dt> 
<dd>The tutorial will give an introduction to how AssetPack can be used.</dd> 
<dt>Mojolicious::Plugin::AssetPack::Guides::Developing</dt> 
<dd>The &quot;developing&quot; guide will give insight on how to do effective development with AssetPack and more details about the internals in this plugin.</dd> 
<dt>Mojolicious::Plugin::AssetPack::Guides::Cookbook</dt> 
<dd>The cookbook has various receipes on how to cook with AssetPack.</dd>
</dl> <h2>HELPERS</h2> <h3>asset</h3>
<pre>  $self = $app-&gt;asset;
  $self = $c-&gt;asset;
  $bytestream = $c-&gt;asset($topic, @args);
  $bytestream = $c-&gt;asset(&quot;app.css&quot;, media =&gt; &quot;print&quot;);
</pre>
<p>asset() is the main entry point to this plugin. It can either be used to access the Mojolicious::Plugin::AssetPack instance or as a tag helper.</p>
<p>The helper name &quot;asset&quot; can be customized by specifying &quot;helper&quot; when registering the plugin.</p> <h2>ATTRIBUTES</h2> <h3>minify</h3>
<pre>  $bool = $self-&gt;minify;
  $self = $self-&gt;minify($bool);
</pre>
<p>Set this to true to combine and minify the assets. Defaults to false if &quot;mode&quot; in Mojolicious is &quot;development&quot; and true otherwise.</p> <h3>route</h3>
<pre>  $route = $self-&gt;route;
  $self = $self-&gt;route($route);
</pre>
<p>A Mojolicious::Routes::Route object used to serve assets. The default route responds to HEAD and GET requests and calls <b>serve_asset()</b> on &quot;store&quot; to serve the asset.</p>
<p>The default route will be built and added to the application when &quot;process&quot; is called the first time.</p> <h3>store</h3>
<pre>  $obj = $self-&gt;store;
  $self = $self-&gt;store(Mojolicious::Plugin::AssetPack::Store-&gt;new);
</pre>
<p>Holds a Mojolicious::Plugin::AssetPack::Store object used to locate, store and serve assets.</p> <h3>tag_for</h3>
<p>Deprecated. Use &quot;renderer&quot; in Mojolicious::Plugin::AssetPack::Asset instead.</p> <h3>ua</h3>
<pre>  $ua = $self-&gt;ua;
</pre>
<p>Holds a Mojo::UserAgent which can be used to fetch assets either from local application or from remote web servers.</p> <h2>METHODS</h2> <h3>pipe</h3>
<pre>  $obj = $self-&gt;pipe($name);
  $obj = $self-&gt;pipe(&quot;Css&quot;);
</pre>
<p>Will return a registered pipe by $name or &quot;undef&quot; if none could be found.</p> <h3>process</h3>
<pre>  $self = $self-&gt;process($topic =&gt; @assets);
  $self = $self-&gt;process($definition_file);
</pre>
<p>Used to process assets. A $definition_file can be used to define $topic and @assets in a separate file.</p>
<p>$definition_file defaults to &quot;assetpack.def&quot;.</p> <h3>processed</h3>
<pre>  $collection = $self-&gt;processed($topic);
</pre>
<p>Can be used to retrieve a Mojo::Collection object, with zero or more Mojolicious::Plugin::AssetPack::Asset objects.</p> <h3>register</h3>
<pre>  $self-&gt;register($app, \%config);
</pre>
<p>Used to register the plugin in the application. %config can contain:</p>
<ul> <li>helper <p>Name of the helper to add to the application. Default is &quot;asset&quot;.</p> </li> <li>pipes <p>This argument is mandatory and need to contain a complete list of pipes that is needed. Example:</p>  <pre>  $app-&gt;plugin(AssetPack =&gt; {pipes =&gt; [qw(Sass Css Combine)]);
    </pre> </li> <li>proxy <p>A hash of proxy settings. Set this to 0 to disable proxy detection. Currently only &quot;no_proxy&quot; is supported, which will set which requests that should bypass the proxy (if any proxy is detected). Default is to bypass all requests to localhost.</p> <p>See &quot;detect&quot; in Mojo::UserAgent::Proxy for more information.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::Webpack.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2020, Jan Henning Thorsen</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>AUTHOR</h2>
<p>Jan Henning Thorsen - &quot;jhthorsen@cpan.org&quot;</p>
<p>Alexander Rymasheusky</p>
<p>Mark Grimes - &quot;mgrimes@cpan.org&quot;</p>
<p>Per Edin - &quot;info@peredin.com&quot;</p>
<p>Viktor Turskyi</p>
