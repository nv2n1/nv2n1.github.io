---
title: "URI::Find::Simple(3)"
name: "uri-find-simple"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-find-simple/"
description: "URI::Find::Simple – a simple interface to URI::Find"
---

<p>URI::Find::Simple – a simple interface to URI::Find</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::Find::Simple qw( list_uris );
  my @list = list_uris($text);
  my $html = change_uris($text, sub { "&lt;a href=\"$_[0]\"&gt;$_[0]&lt;/a&gt;" } );</code></pre><h2>DESCRIPTION</h2>
<p>URI::Find is all very well, but sometimes you just want a list of the links in a given piece of text, or you want to change all the urls in some text somehow, and don't want to mess with callback interfaces.</p>
<p>This module uses URI::Find, but hides the callback interface, providing two functions - one to list all the uris, and one to change all the uris.</p> <h3>list_uris( text )</h3>
<p>returns a list of all the uris in the passed string, in the form output by the URI-&gt;as_string function, not the form that they exist in the text.</p> <h3>change_uris( text, sub { code } )</h3>
<p>the passed sub is called for every found uri in the text, and it's return value is substituted into the string. Returns the changed string.</p> <h2>CAVEATS, BUGS, ETC</h2>
<p>The change_uris function is only just nicer than the callback interface. In some ways it's worse. I's prefer to just pass an s/// operator somehow, but I don't think that's possible.</p>
<p>The list_uris function returns the stringified versions of the URI objects, this seemed to be the sensible thing. To present a consistent interface, the change_uris function operates on these strings as well, which are not the same as the strings actually present in the original. Therefore this code:</p>

<pre>  my $text = change_uris($text, sub { shift } );
</pre>
<p>may not return the same thing you pass it. URIs such as &lt;URI:http://jerakeen.org&gt; will be converted to the string 'http://jerakeen.org'.</p> <h2>SEE ALSO</h2>
<p>URI::Find, URI::Find::Iterator, URI, HTML::LinkExtor, HTML::LinkExtractor.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/URI-Find-Simple&gt;</p> <h2>AUTHOR</h2>
<p>Tom Insam &lt;tom@jerakeen.org&gt; inspired by Paul Mison &lt;paul@husk.org&gt;</p>
<p>This module is now maintained by Neil Bowers &lt;neilb@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004 Tom Insam &lt;tom@jerakeen.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
