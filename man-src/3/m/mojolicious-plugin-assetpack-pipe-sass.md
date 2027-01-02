---
title: "Mojolicious::Plugin::AssetPack::Pipe::Sass(3)"
name: "mojolicious-plugin-assetpack-pipe-sass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-sass/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Sass – Process sass and scss files"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Sass – Process sass and scss files</p> <h2>SYNOPSIS</h2>
<h3>Application</h3><pre><code>  plugin AssetPack =&gt; {pipes =&gt; [qw(Sass Css Combine)]};
  $self-&gt;pipe("Sass")-&gt;functions({
    q[image-url($arg)] =&gt; sub {
      my ($pipe, $arg) = @_;
      return sprintf "url(/assets/%s)", $_[1];
    }
  });</code></pre><h3>Sass file</h3><p>The sass file below shows how to use the custom "image-url" function:</p><pre><code>  body {
    background: #fff image-url('img.png') top left;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::Sass will process sass and scss files.</p>
<p>This module require either the optional module CSS::Sass or the &quot;sass&quot; program to be installed. &quot;sass&quot; will be automatically installed using &lt;https://rubygems.org/&gt; unless already available.</p> <h2>ATTRIBUTES</h2> <h3>functions</h3>
<pre>  $hash_ref = $self-&gt;functions;
</pre>
<p>Used to define custom SASS functions. Note that the functions will be called with $self as the first argument, followed by any arguments from the SASS function. This invocation is EXPERIMENTAL, but will hopefully not change.</p>
<p>This attribute requires CSS::Sass to work. It will not get passed on to the &quot;sass&quot; executable.</p>
<p>See &quot;SYNOPSIS&quot; for example.</p> <h3>generate_source_map</h3>
<pre>  $bool = $self-&gt;generate_source_map;
  $self = $self-&gt;generate_source_map(1);
</pre>
<p>This pipe will generate source maps if true. Default is &quot;1&quot; if &quot;mode&quot; in Mojolicious is &quot;development&quot;.</p>
<p>See also &lt;http://thesassway.com/intermediate/using-source-maps-with-sass&gt; and &lt;https://robots.thoughtbot.com/sass-source-maps-chrome-magic&gt; for more information about the usefulness.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
