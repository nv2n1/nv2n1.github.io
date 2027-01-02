---
title: "Unicornify::URL(3)"
name: "unicornify-url"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicornify-url/"
description: "Unicornify::URL – OMG UNICORN AVATAR!"
---

<p>Unicornify::URL – OMG UNICORN AVATAR!</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicornify::URL;
    my $url = unicornify_url( email =&gt; 'larry@wall.org' );</code></pre><h2>DESCRIPTION</h2>
<p>Now you can have your very own generated Unicorn avatar! OMG! SQUEE!</p>
<p>See &lt;http://unicornify.appspot.com/use-it&gt; for more information. *heart*</p> <h2>Functions</h2>
<p><i></i><b><i>unicornify_url</i></b><i></i></p>

<pre>    my $url = unicornify_url( email =&gt; $email, %options );
</pre>
<p>Constructs a URL to fetch the unicorn avatar for the given $email address.</p>
<p>%options are optional. &quot;unicornify_url&quot; will accept all the options of &quot;gravatar_url&quot; in Gravatar::URL but as of this time only &quot;size&quot; has any effect.</p>
<p>size</p>
<p>Specifies the desired width and height of the avatar (they are square) in pixels.</p>
<p>As of this writing, valid values are from 32 to 128. The default is 32.</p> <h2>SEE ALSO</h2>
<p>Gravatar::URL</p>
<p>Acme::Pony</p>
<p>&quot;The Last Unicorn&quot;</p>
