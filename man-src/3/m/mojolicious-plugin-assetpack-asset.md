---
title: "Mojolicious::Plugin::AssetPack::Asset(3)"
name: "mojolicious-plugin-assetpack-asset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-asset/"
description: "Mojolicious::Plugin::AssetPack::Asset – An asset"
---

<p>Mojolicious::Plugin::AssetPack::Asset – An asset</p> <h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Asset represents an asset.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Plugin::AssetPack::Asset;
  my $asset = Mojolicious::Plugin::AssetPack::Asset-&gt;new(url =&gt; "...");</code></pre><h2>ATTRIBUTES</h2> <h3>checksum</h3>
<pre>  $str = $self-&gt;checksum;
  $self = $self-&gt;checksum($str);
</pre>
<p>The checksum of &quot;content&quot;.</p> <h3>format</h3>
<pre>  $str = $self-&gt;format;
  $self = $self-&gt;format($str);
</pre>
<p>The format of &quot;content&quot;. Defaults to the extension of &quot;url&quot; or empty string.</p> <h3>minified</h3>
<pre>  $bool = $self-&gt;minified;
  $self = $self-&gt;minified($bool);
</pre>
<p>Will be set to true if either &quot;url&quot; contains &quot;min&quot; or if a pipe has minified &quot;content&quot;.</p> <h3>name</h3>
<pre>  $str = $self-&gt;name;
</pre>
<p>Returns the basename of &quot;url&quot;, without extension.</p> <h3>renderer</h3>
<pre>  $code = $self-&gt;renderer;
  $self = $self-&gt;renderer(sub { my ($self, $c) = @_; $c-&gt;render(data =&gt; &quot;...&quot;&quot;); })
</pre>
<p>Can be used to register a custom render method for this asset. This is called by &quot;serve_asset&quot; in Mojolicious::Plugin::AssetPack::Store.</p> <h3>tag_for</h3>
<pre>  $code = $self-&gt;tag_for;
  $self = $self-&gt;tag_for(sub { my ($c, \%args, @attrs) = @_; return qq(&lt;link rel=&quot;...&quot;&gt;) });
</pre>
<p>Used to register a custom tag renderer for this asset. The arguments passed in are:</p>
<ul> <li>$c <p>The Mojolicious::Controller object used for this request.</p> </li> <li>%args <p>A hash-ref with &quot;base_url&quot; and topic.</p> </li> <li>@attrs <p>The HTML attributes passed in from the template.</p> </li> <li>  </li>
</ul> <h3>url</h3>
<pre>  $str = $self-&gt;url;
</pre>
<p>Returns the location of the asset.</p> <h2>METHODS</h2> <h3>asset</h3>
<pre>  $asset = $self-&gt;asset;
</pre>
<p>Returns a new Mojo::Asset::File or Mojo::Asset::Memory object, with the content or path from this object.</p>
<p>This method is EXPERIMENTAL.</p> <h3>content</h3>
<pre>  $bytes = $self-&gt;content;
  $self = $self-&gt;content($bytes);
  $self = $self-&gt;content(Mojo::Asset::Memory-&gt;new);
</pre>
<p>Used to get or set the content of this asset. The default will be built from passing &quot;url&quot; to &quot;file&quot; in Mojolicious::Plugin::AssetPack::Store.</p> <h3>path</h3>
<pre>  $str = $self-&gt;path;
</pre>
<p>Returns a Mojo::File object that holds the location to the asset on disk or &quot;undef&quot; if this asset is in memory.</p> <h3>size</h3>
<pre>  $int = $self-&gt;size;
</pre>
<p>Returns the size of the asset in bytes.</p> <h3>url_for</h3>
<pre>  $url = $self-&gt;url_for($c);
</pre>
<p>Returns a Mojo::URL object for this asset. $c need to be a Mojolicious::Controller.</p> <h3>FROM_JSON</h3>
<pre>  $self = $self-&gt;FROM_JSON($hash_ref);
</pre>
<p>The opposite of &quot;TO_JSON&quot;. Will set the read/write &quot;ATTRIBUTES&quot; from the values in $hash_ref.</p> <h3>TO_JSON</h3>
<pre>  $hash_ref = $self-&gt;FROM_JSON;
</pre>
<p>The opposite of &quot;FROM_JSON&quot;. Will generate a hash ref from &quot;ATTRIBUTES&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
