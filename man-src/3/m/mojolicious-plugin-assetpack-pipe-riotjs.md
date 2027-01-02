---
title: "Mojolicious::Plugin::AssetPack::Pipe::Riotjs(3)"
name: "mojolicious-plugin-assetpack-pipe-riotjs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-riotjs/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Riotjs – Process Riotjs .tag files"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Riotjs – Process Riotjs .tag files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Lite;
  plugin AssetPack =&gt; {pipes =&gt; [qw(Riotjs JavaScript)]};</code></pre><p>Note that the above will not load the other default pipes, such as Mojolicious::Plugin::AssetPack::Pipe::Css.</p><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::Riotjs will process &lt;http://riotjs.com/&gt; &quot;.tag&quot; files.</p>
<p>This module require &lt;https://www.npmjs.com/&gt; to compile Riotjs tag files.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
