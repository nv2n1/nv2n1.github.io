---
title: "HTML::LinkExtor(3)"
name: "html-linkextor"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-linkextor/"
description: "HTML::LinkExtor – Extract links from an HTML document"
---

<p>HTML::LinkExtor – Extract links from an HTML document</p> <h2>SYNOPSIS</h2>
<pre><code> require HTML::LinkExtor;
 $p = HTML::LinkExtor-&gt;new(\&amp;cb, "http://www.perl.org/");
 sub cb {
     my($tag, %links) = @_;
     print "$tag @{[%links]}\n";
 }
 $p-&gt;parse_file("index.html");</code></pre><h2>DESCRIPTION</h2>
<p><i>HTML::LinkExtor</i> is an HTML parser that extracts links from an HTML document. The <i>HTML::LinkExtor</i> is a subclass of <i>HTML::Parser</i>. This means that the document should be given to the parser by calling the $p-&gt;<b>parse()</b> or $p-&gt;<b>parse_file()</b> methods.</p>
<dl> 
<dt>$p = HTML::LinkExtor-&gt;new</dt> 
 
<dt>$p = HTML::LinkExtor-&gt;new( $callback )</dt> 
 
<dt>$p = HTML::LinkExtor-&gt;new( $callback, $base )</dt> 
<dd>The constructor takes two optional arguments. The first is a reference to a callback routine. It will be called as links are found. If a callback is not provided, then links are just accumulated internally and can be retrieved by calling the $p-&gt;<b>links()</b> method. <p>The $base argument is an optional base URL used to absolutize all URLs found. You need to have the <i>URI</i> module installed if you provide $base.</p> <p>The callback is called with the lowercase tag name as first argument, and then all link attributes as separate key/value pairs. All non-link attributes are removed.</p> </dd> 
<dt>$p-&gt;links</dt> 
<dd>Returns a list of all links found in the document. The returned values will be anonymous arrays with the following elements:  <pre>  [$tag, $attr =&gt; $url1, $attr2 =&gt; $url2,...]
    </pre> <p>The $p-&gt;links method will also truncate the internal link list. This means that if the method is called twice without any parsing between them the second call will return an empty list.</p> <p>Also note that $p-&gt;links will always be empty if a callback routine was provided when the <i>HTML::LinkExtor</i> was created.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>This is an example showing how you can extract links from a document received using LWP:</p>

<pre>  use LWP::UserAgent;
  use HTML::LinkExtor;
  use URI::URL;
  $url = &quot;http://www.perl.org/&quot;;  # for instance
  $ua = LWP::UserAgent-&gt;new;
  # Set up a callback that collect image links
  my @imgs = ();
  sub callback {
     my($tag, %attr) = @_;
     return if $tag ne 'img';  # we only look closer at &lt;img ...&gt;
     push(@imgs, values %attr);
  }
  # Make the parser.  Unfortunately, we don't know the base yet
  # (it might be different from $url)
  $p = HTML::LinkExtor-&gt;new(\&amp;callback);
  # Request document and parse it as it arrives
  $res = $ua-&gt;request(HTTP::Request-&gt;new(GET =&gt; $url),
                      sub {$p-&gt;parse($_[0])});
  # Expand all image URLs to absolute ones
  my $base = $res-&gt;base;
  @imgs = map { $_ = url($_, $base)-&gt;abs; } @imgs;
  # Print them out
  print join(&quot;\n&quot;, @imgs), &quot;\n&quot;;
</pre> <h2>SEE ALSO</h2>
<p>HTML::Parser, HTML::Tagset, LWP, URI::URL</p> <h2>COPYRIGHT</h2>
<p>Copyright 1996-2001 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
