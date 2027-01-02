---
title: "WWW::Wikipedia(3)"
name: "www-wikipedia"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-wikipedia/"
description: "WWW::Wikipedia – Automated interface to the Wikipedia"
---

<p>WWW::Wikipedia – Automated interface to the Wikipedia</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Wikipedia;
  my $wiki = WWW::Wikipedia-&gt;new();
  ## search for 'perl' 
  my $result = $wiki-&gt;search( 'perl' );
  ## if the entry has some text print it out
  if ( $result-&gt;text() ) { 
      print $result-&gt;text();
  }
  ## list any related items we can look up 
  print join( "\n", $result-&gt;related() );</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Wikipedia provides an automated interface to the Wikipedia &lt;http://www.wikipedia.org&gt;, which is a free, collaborative, online encyclopedia. This module allows you to search for a topic and return the resulting entry. It also gives you access to related topics which are also available via the Wikipedia for that entry.</p> <h2>INSTALLATION</h2>
<p>To install this module type the following:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor. You can pass it a two letter language code, or nothing to let it default to 'en'.</p>

<pre>    ## Default: English
    my $wiki = WWW::Wikipedia-&gt;new();
    ## use the French wiki instead
    my $wiki = WWW::Wikipedia-&gt;new( language =&gt; 'fr' );
</pre>
<p>WWW::Wikipedia is a subclass of LWP::UserAgent. If you would like to have more control over the user agent (control timeouts, proxies ...) you have full access.</p>

<pre>    ## set HTTP request timeout
    my $wiki = WWW::Wikipedia-&gt;new();
    $wiki-&gt;timeout( 2 );
</pre>
<p>You can turn off the following of wikipedia redirect directives by passing a false value to &quot;follow_redirects&quot;.</p>
<p>Together with the Wiki markup, some entries include HTML tags. They can be stripped out using the &quot;clean_html&quot; option:</p>

<pre>   my $wiki = WWW::Wikipedia-&gt;new( clean_html =&gt; 1 );
</pre>
<p>See &quot;clean_html&quot; documentation below for details.</p> <h3><b>language()</b></h3>
<p>This allows you to get and set the language you want to use. Two letter language codes should be used. The default is 'en'.</p>

<pre>    my $wiki = WWW::Wikipedia-&gt;new( language =&gt; 'es' );
    
    # Later on...
    $wiki-&gt;language( 'fr' );
</pre> <h3><b>clean_html()</b></h3>
<p>Allows you to get/set if HTML is being stripped out.</p>

<pre>    # set HTML strip
    $wiki-&gt;clean_html( 1 );
</pre>
<p>This option removes all tags and attributes they might have. Their contents, however, is maintained (for now). Comments are also removed.</p> <h3><b>follow_redirects()</b></h3>
<p>By default, wikipeda redirect directives are followed. Set this to false to turn that off.</p> <h3><b>search()</b></h3>
<p>Which performs the search and returns a WWW::Wikipedia::Entry object which you can query further. See WWW::Wikipedia::Entry docs for more info.</p>

<pre>    $entry = $wiki-&gt;search( 'Perl' );
    print $entry-&gt;text();
</pre>
<p>If there's a problem connecting to Wikipedia, &quot;undef&quot; will be returned and the error message will be stored in &quot;error()&quot;.</p> <h3><b>random()</b></h3>
<p>This method fetches a random wikipedia page.</p> <h3><b>error()</b></h3>
<p>This is a generic error accessor/mutator. You can retrieve any searching error messages here.</p> <h2>TODO</h2>
<ul> <li>Be more specific on the HTML clean methodology. For now all tags are removed, keeping only their contents. In the future the behaviour might change accordingly with each specific tag.</li> <li>Watch the development of Special:Export XML formatting, eg: http://en.wikipedia.org/wiki/Special:Export/perl</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>LWP::UserAgent</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/edsu/www-wikipedia&gt;</p> <h2>AUTHORS</h2>
<p>Ed Summers &lt;ehs@pobox.com&gt;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2017 by Ed Summers</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
