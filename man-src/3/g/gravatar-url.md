---
title: "Gravatar::URL(3)"
name: "gravatar-url"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gravatar-url/"
description: "Gravatar::URL – Make URLs for Gravatars from an email address"
---

<p>Gravatar::URL – Make URLs for Gravatars from an email address</p> <h2>SYNOPSIS</h2>
<pre><code>    use Gravatar::URL;
    my $gravatar_id  = gravatar_id($email);
    my $gravatar_url = gravatar_url(email =&gt; $email);</code></pre><h2>DESCRIPTION</h2>
<p>A Gravatar is a Globally Recognized Avatar for a given email address. This allows you to have a global picture associated with your email address. You can look up the Gravatar for any email address by constructing a URL to get the image from gravatar.com. This module does that.</p>
<p>Examples of use include the author faces on &lt;http://search.cpan.org&gt;.</p>
<p>See &lt;http://gravatar.com&gt; for more info.</p> <h2>Functions</h2>
<p><i></i><b><i>gravatar_url</i></b><i></i></p>

<pre>    # By email
    my $url = gravatar_url( email =&gt; $email, %options );
    # By gravatar ID
    my $url = gravatar_url( id =&gt; $id, %options );
</pre>
<p>Constructs a URL to fetch the gravatar for a given $email or $id.</p>
<p>$id is a gravatar ID. See &quot;gravatar_id&quot; for more information.</p>
<p>%options are optional and are...</p>
<p>rating</p>
<p>A user can rate how offensive the content of their gravatar is, like a movie. The ratings are g, pg, r and x. If you specify a rating it is the highest rating that will be given.</p>

<pre>    rating =&gt; &quot;r&quot;   # includes g, pg and r
</pre>
<p>size</p>
<p>Specifies the desired width and height of the gravatar (gravatars are square).</p>
<p>Valid values are from 1 to 512 inclusive. Any size other than 80 may cause the original gravatar image to be downsampled using bicubic resampling before output.</p>

<pre>    size    =&gt; 40,  # 40 x 40 image
</pre>
<p>default</p>
<p>The url to use if the user has no gravatar or has none that fits your rating requirements.</p>

<pre>    default =&gt; &quot;https://secure.wikimedia.org/wikipedia/en/wiki/File:Mad30.jpg&quot;
</pre>
<p>Relative URLs will be relative to the base (ie. gravatar.com), not your web site.</p>
<p>Gravatar defines special values that you may use as a default to produce dynamic default images. These are &quot;identicon&quot;, &quot;monsterid&quot;, &quot;wavatar&quot; and &quot;retro&quot;. &quot;404&quot; will cause the URL to return an HTTP 404 &quot;Not Found&quot; error instead whereas &quot;mm&quot; will display the same &quot;mystery man&quot; image for all missing people. See &lt;http://en.gravatar.com/site/implement/url&gt; for more info.</p>
<p>If omitted, Gravatar will serve up their default image, the blue G.</p>
<p>border</p>
<p><b>DEPRECATED!</b> This key has been removed from the Gravatar protocol. It will be removed from future versions of Gravatar::URL.</p>
<p>Gravatars can be requested to have a 1 pixel colored border. If you'd like that, pass in the color to border as a 3 or 6 digit hex string.</p>

<pre>    border =&gt; &quot;000000&quot;,  # a black border, like my soul
    border =&gt; &quot;000&quot;,     # black, but in 3 digits
</pre>
<p>base</p>
<p>This is the URL of the location of the Gravatar server you wish to grab Gravatars from. Defaults to &lt;http://www.gravatar.com/avatar/&quot;&gt; for HTTP and &lt;https://secure.gravatar.com/avatar/&gt; for HTTPS.</p>
<p>short_keys</p>
<p>If true, use short key names when constructing the URL. &quot;s&quot; instead of &quot;size&quot;, &quot;r&quot; instead of &quot;ratings&quot; and so on.</p>
<p>short_keys defaults to true.</p>
<p>https</p>
<p>If true, serve avatars over HTTPS instead of HTTP.</p>
<p>You should select this option if your site is served over HTTPS to avoid browser warnings about the presence of insecure content.</p>
<p>https defaults to false.</p>
<p><i></i><b><i>gravatar_id</i></b><i></i></p>

<pre>    my $id = gravatar_id($email);
</pre>
<p>Converts an $email address into its Gravatar $id.</p> <h2>THANKS</h2>
<p>Thanks to gravatar.com for coming up with the whole idea and Ashley Pond V from whose Template::Plugin::Gravatar I took most of the original code.</p> <h2>LICENSE</h2>
<p>Copyright 2007 - 2009, Michael G Schwern &lt;schwern@pobox.com&gt;. Copyright 2011, Francois Marier &lt;fmarier@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/artistic.html</i></p> <h2>SEE ALSO</h2>
<p>Template::Plugin::Gravatar - a Gravatar plugin for Template Toolkit</p>
<p>&lt;http://www.gravatar.com&gt; - The Gravatar web site</p>
<p>&lt;http://en.gravatar.com/site/implement/url&gt; - The Gravatar URL implementor's guide</p>
