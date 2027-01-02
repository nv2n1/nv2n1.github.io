---
title: "Mojolicious::Plugin::AssetPack::Guides::Developing(3)"
name: "mojolicious-plugin-assetpack-guides-developing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-guides-developing/"
description: "Mojolicious::Plugin::AssetPack::Guides::Developing – Developing with AssetPack"
---

<p>Mojolicious::Plugin::AssetPack::Guides::Developing – Developing with AssetPack</p> <h2>OVERVIEW</h2>
<p>This guide will provide a setup for effective development with Mojolicious::Plugin::AssetPack.</p> <h2>GUIDE</h2> <h3>Environment variables</h3>
<p>It is possible to set environment variables to change the behavior of AssetPack:</p>
<ul> <li>MOJO_ASSETPACK_DEBUG <p>Set this environment variable to get more debug to STDERR. Currently you can set it to a value between 0 and 3, where 3 provides the most debug.</p> </li> <li>MOJO_ASSETPACK_LAZY <p>Set this environment variable if you want to delay processing the assets until they are requested. This can be very useful while developing when the assets are changed frequently.</p> </li>
</ul> <h3>Faster development cycle</h3>
<p>For a faster development cycle, you can use MOJO_ASSETPACK_LAZY. This environment variable will make AssetPack only rebuild the asset that is in use on the current web page.</p>

<pre>  $ MOJO_ASSETPACK_LAZY=1 morbo myapp.pl
</pre> <h3>Enforcing production assets</h3>
<p>To be sure that production assets are built correctly, you can add a unit test like the one below. This is especially important if you are using &quot;MOJO_ASSETPACK_LAZY&quot;.</p>

<pre>  use Test::Mojo;
  use Test::More;
  $ENV{MOJO_MODE} = &quot;production&quot;;
  my $t = Test::Mojo-&gt;new(&quot;MyApp&quot;);
  $t-&gt;get_ok(&quot;/&quot;)
    -&gt;element_exists(q(head link[href$=&quot;/app.css&quot;]))
    -&gt;element_exists(q(body script[src$=&quot;/app.js&quot;]));
  done_testing;
</pre>
<p>The element_exists() tests should match the topics defined when defining the different assets.</p> <h2>Optional modules</h2>
<p>There are some optional modules you might want to install:</p>
<ul> <li>CSS::Minifier::XS <p>Used by Mojolicious::Plugin::AssetPack::Pipe::Css.</p> </li> <li>CSS::Sass <p>Used by Mojolicious::Plugin::AssetPack::Pipe::Sass.</p> </li> <li>IO::Socket::SSL <p>Required if you want to download assets served over SSL.</p> </li> <li>JavaScript::Minifier::XS <p>Used by Mojolicious::Plugin::AssetPack::Pipe::JavaScript.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack, Mojolicious::Plugin::AssetPack::Guides::Cookbook and Mojolicious::Plugin::AssetPack::Guides::Tutorial.</p>
