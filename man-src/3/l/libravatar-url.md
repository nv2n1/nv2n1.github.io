---
title: "Libravatar::URL(3)"
name: "libravatar-url"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libravatar-url/"
description: "Libravatar::URL – Make URLs for Libravatars from an email address"
---

<p>Libravatar::URL – Make URLs for Libravatars from an email address</p> <h2>SYNOPSIS</h2>
<pre><code>    use Libravatar::URL;
    my $url = libravatar_url( email =&gt; 'larry@example.org' );</code></pre><h2>DESCRIPTION</h2>
<p>See &lt;http://www.libravatar.org&gt; for more information.</p> <h2>Functions</h2>
<p><i></i><b><i>libravatar_url</i></b><i></i></p>

<pre>    # By email
    my $url = libravatar_url( email =&gt; $email, %options );
    # By OpenID
    my $url = libravatar_url( openid =&gt; $openid, %options );
</pre>
<p>Constructs a URL to fetch the Libravatar for the given $email address or $openid URL.</p>
<p>%options are optional. &quot;libravatar_url&quot; will accept all the options of &quot;gravatar_url&quot; in Gravatar::URL except for &quot;rating&quot; and &quot;border&quot;.</p>
<p>The available options are...</p>
<p>size</p>
<p>Specifies the desired width and height of the avatar (they are square).</p>
<p>Valid values are from 1 to 512 inclusive. Any size other than 80 may cause the original image to be downsampled using bicubic resampling before output.</p>

<pre>    size    =&gt; 40,  # 40 x 40 image
</pre>
<p>default</p>
<p>The url to use if the user has no avatar.</p>

<pre>    default =&gt; &quot;http://www.example.org/nobody.jpg&quot;
</pre>
<p>Relative URLs will be relative to the base (ie. libravatar.org), not your web site.</p>
<p>Libravatar defines special values that you may use as a default to produce dynamic default images. These are &quot;identicon&quot;, &quot;monsterid&quot;, &quot;wavatar&quot; and &quot;retro&quot;. &quot;404&quot; will cause the URL to return an HTTP 404 &quot;Not Found&quot; error instead and &quot;mm&quot; will display the same &quot;mystery man&quot; image for everybody. See &lt;http://www.libravatar.org/api&gt; for more info.</p>
<p>If omitted, Libravatar will serve up their default image, the orange butterfly.</p>
<p>base</p>
<p>This is the URL of the location of the Libravatar server you wish to grab avatars from. Defaults to &lt;http://cdn.libravatar.org/avatar/&gt; for HTTP and &lt;https://seccdn.libravatar.org/avatar/&gt; for HTTPS.</p>
<p>short_keys</p>
<p>If true, use short key names when constructing the URL. &quot;s&quot; instead of &quot;size&quot;, &quot;d&quot; instead of &quot;default&quot; and so on.</p>
<p>short_keys defaults to true.</p>
<p>https</p>
<p>If true, serve avatars over HTTPS instead of HTTP.</p>
<p>You should select this option if your site is served over HTTPS to avoid browser warnings about the presence of insecure content.</p>
<p>https defaults to false.</p> <h2>LICENSE</h2>
<p>Copyright 2011, Francois Marier &lt;fmarier@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/artistic.html</i></p> <h2>SEE ALSO</h2>
<p>&lt;http://www.libravatar.org&gt; - The Libravatar web site</p>
<p>&lt;http://www.libravatar.org/api&gt; - The Libravatar API documentation</p>
