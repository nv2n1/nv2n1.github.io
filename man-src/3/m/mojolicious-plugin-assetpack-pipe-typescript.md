---
title: "Mojolicious::Plugin::AssetPack::Pipe::TypeScript(3)"
name: "mojolicious-plugin-assetpack-pipe-typescript"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-typescript/"
description: "Mojolicious::Plugin::AssetPack::Pipe::TypeScript – Process TypeScript .ts files"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::TypeScript – Process TypeScript .ts files</p> <h2>SYNOPSIS</h2>
<pre><code>  $app-&gt;plugin(pipes =&gt; [qw(TypeScript JavaScript Combine)]);
  $app-&gt;asset-&gt;process("app.js" =&gt; qw(foo.ts));</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::TypeScript will process &lt;https://www.typescriptlang.org/&gt; files into JavaScript.</p>
<p>This module require the &quot;typescript-simple&quot; nodejs library to be installed. &quot;typescript-simple&quot; will be automatically installed using &lt;https://www.npmjs.com/&gt; unless already installed.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
