---
title: "Mojolicious::Plugin::AssetPack::Pipe::Jpeg(3)"
name: "mojolicious-plugin-assetpack-pipe-jpeg"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-jpeg/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Jpeg – Crush JPEG image files"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Jpeg – Crush JPEG image files</p> <h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::Jpeg can be used to crush &quot;jpeg&quot; image files.</p>
<p>This pipe is EXPERIMENTAL. Feedback wanted.</p> <h2>ATTRIBUTES</h2> <h3>app</h3>
<pre>  $str = $self-&gt;app;
  $self = $self-&gt;app(&quot;jpegoptim&quot;);
</pre>
<p>Can be used to set a custom application instead of &quot;jpegoptim&quot;.</p> <h3>app_args</h3>
<pre>  $array = $self-&gt;app_args;
  $self = $self-&gt;app_args([qw(-f --stdin --stdout)]);
</pre>
<p>Can be used to set custom &quot;app&quot; arguments. The special $input string in the argument list will be replaced with the path to a temp file holding the image data.</p>
<p>If no $input element is found in the &quot;app_args&quot; list, then STDIN and STDOUT will be used instead.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
