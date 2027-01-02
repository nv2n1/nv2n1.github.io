---
title: "Mojolicious::Plugin::AssetPack::Util(3)"
name: "mojolicious-plugin-assetpack-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-util/"
description: "Mojolicious::Plugin::AssetPack::Util – Utility functions for pipes"
---

<p>Mojolicious::Plugin::AssetPack::Util – Utility functions for pipes</p> <h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Util holds utility functions.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Plugin::AssetPack::Util;
  use Mojolicious::Plugin::AssetPack::Util qw(checksum diag DEBUG)</code></pre><h2>FUNCTIONS</h2> <h3>checksum</h3>
<pre>  $str = checksum $bytes;
</pre>
<p>Used to calculate checksum of $bytes.</p> <h3>diag</h3>
<pre>  diag &quot;some messsage&quot;;
  diag &quot;some %s&quot;, &quot;messsage&quot;;
</pre>
<p>Same as warn(), but with a prefix. It will also use sprintf() if more than one argument is given.</p> <h3>dumper</h3>
<pre>  $str = dumper $any;
</pre>
<p>Dump a Perl data structure into a single line with Data::Dumper.</p> <h3>has_ro</h3>
<p>Same as &quot;has&quot; in Mojo::Base, but creates a read-only attribute.</p> <h3>load_module</h3>
<pre>  $module = load_module $module;
</pre>
<p>Used to load a $module. Will confess on failure.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
