---
title: "Mojolicious::Plugin::AssetPack::Pipe::Favicon(3)"
name: "mojolicious-plugin-assetpack-pipe-favicon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-favicon/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Favicon – Generate favicons"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Favicon – Generate favicons</p> <h2>SYNOPSIS</h2>
<h3>Application</h3><pre><code>  plugin AssetPack =&gt; {pipes =&gt; ["Favicon"]};
  app-&gt;asset-&gt;pipe("Favicon")-&gt;api_key("fd27cc5654345678765434567876545678765556");
  app-&gt;asset-&gt;process("favicon.ico" =&gt; "images/favicon.png");
  # Can also register variations of the favicon:
  app-&gt;asset-&gt;process("favicon.variant1.ico" =&gt; "images/favicon1.png");
  app-&gt;asset-&gt;process("favicon.variant2.ico" =&gt; "images/favicon2.png");</code></pre><p>Note that the topic must be either "favicon.ico" or "favicon.some_identifier.ico".</p><p>The input image file should be a 260x260 PNG file for optimal results.</p><h3>Template</h3><pre><code>  %= asset "favicon.ico"</code></pre><p>The above template will expand to whatever HTML that &lt;http://realfavicongenerator.net&gt; has generated, based on "design". Example:</p><pre><code>  &lt;link rel="icon" type="image/png" href="/asset/52eaz7613a/favicon-16x16.png" sizes="16x16"&gt;
  &lt;link rel="icon" type="image/png" href="/asset/65428718f1/favicon-32x32.png" sizes="32x32"&gt;
  &lt;link rel="apple-touch-icon" sizes="114x114" href="/asset/9aab8718f1/apple-touch-icon-114x114.png"&gt;
  &lt;link rel="apple-touch-icon" sizes="152x152" href="/asset/feee661542/apple-touch-icon-152x152.png"&gt;
  &lt;meta name="msapplication-square310x310logo" content="/asset/123ab718f1/largelogo.png"&gt;
  &lt;meta name="msapplication-wide310x150logo" content="/asset/a827bfddf0/widelogo.png"&gt;</code></pre><p>By default this pipe will only create desktop icons. Configure "design" for more icons.</p><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::AssetPack::Pipe::Favicon uses &lt;http://realfavicongenerator.net&gt; to generate all the different favicons that is required for your site.</p>
<p>This pipe is EXPERIMENTAL. Let me know if you are using it.</p> <h2>ATTRIBUTES</h2> <h3>api_key</h3>
<pre>  $self = $self-&gt;api_key($key);
  $str = $self-&gt;api_key;
</pre>
<p>An API key obtained from &lt;http://realfavicongenerator.net/api/&gt;.</p> <h3>design</h3>
<pre>  $hash = $self-&gt;design;
  $self = $self-&gt;design({desktop_browser =&gt; {}, ios =&gt; {}, windows =&gt; {}});
</pre>
<p>Can be used to customize the different designs. Look for &quot;favicon_design&quot; on &lt;http://realfavicongenerator.net/api/non_interactive_api&gt; for details.</p> <h3>settings</h3>
<pre>  $hash = $self-&gt;settings;
  $self = $self-&gt;settings({compression =&gt; 3});
</pre>
<p>Can be used to customize the different settings. Look for &quot;settings&quot; on &lt;http://realfavicongenerator.net/api/non_interactive_api&gt; for details.</p> <h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>&lt;http://realfavicongenerator.net&gt;.</p>
<p>&lt;https://css-tricks.com/favicon-quiz/&gt;.</p>
<p>Mojolicious::Plugin::AssetPack.</p>
