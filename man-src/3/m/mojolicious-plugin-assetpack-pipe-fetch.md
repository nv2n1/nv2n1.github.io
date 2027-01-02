---
title: "Mojolicious::Plugin::AssetPack::Pipe::Fetch(3)"
name: "mojolicious-plugin-assetpack-pipe-fetch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-fetch/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Fetch – Fetch related assets"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Fetch – Fetch related assets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Lite;
  plugin AssetPack =&gt; {pipes =&gt; [qw(Css Fetch)]};
  app-&gt;asset-&gt;process(
    "app.css" =&gt;
      "https://maxcdn.bootstrapcdn.com/font-awesome/4.5.0/css/font-awesome.min.css"
  );</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::Fetch will look for &quot;<b>url()</b>&quot; in a CSS file and fetch the resource from the remote location.</p>
<p>Note that this pipe is EXPERIMENTAL and subject for change.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
