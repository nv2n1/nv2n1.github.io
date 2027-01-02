---
title: "Mojolicious::Plugin::AssetPack::Pipe::Png(3)"
name: "mojolicious-plugin-assetpack-pipe-png"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-png/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Png – Crush PNG image files"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Png – Crush PNG image files</p> <h2>SYNOPSIS</h2>
<h3>Application</h3><pre><code>  plugin AssetPack =&gt; {pipes =&gt; ["Png"]};
  # Forces the use of "optipng -clobber -preserve $input"
  app-&gt;asset-&gt;pipe("Png")-&gt;app("optipng");
  # Forces the use of "pngquant --speed 2 -"
  app-&gt;asset-&gt;pipe("Png")-&gt;app("pngquant");
  # Set custom application arguments:
  app-&gt;asset-&gt;pipe("Png")-&gt;app("pngquant")-&gt;app_args([qw(--speed 10 --ordered -)]);</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::Png can be used to crush &quot;png&quot; image files.</p>
<p>This plugin has default settings for &quot;pngquant&quot; (default) and &quot;optipng&quot;. Which will be the default in the future is unknown, so force the one you want in case that matters.</p>
<p>This pipe is EXPERIMENTAL. Feedback wanted.</p>
<p>TODO: Detect which application is installed and use the best available.</p>
<p>TODO: Add support for pngcrush.</p> <h2>ATTRIBUTES</h2> <h3>app</h3>
<pre>  $str = $self-&gt;app;
  $self = $self-&gt;app(&quot;pngquant&quot;);
</pre>
<p>Can be used to set a custom application.</p> <h3>app_args</h3>
<pre>  $array = $self-&gt;app_args;
  $self = $self-&gt;app_args([qw(-clobber $input)]);
</pre>
<p>Can be used to set custom &quot;app&quot; arguments. The special $input string in the argument list will be replaced with the path to a temp file holding the image data.</p>
<p>If no $input element is found in the &quot;app_args&quot; list, then STDIN and STDOUT will be used instead.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
