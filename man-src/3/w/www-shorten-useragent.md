---
title: "WWW::Shorten::UserAgent(3)"
name: "www-shorten-useragent"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-shorten-useragent/"
description: "WWW::Shorten::UserAgent – LWP::UserAgent subclass for WWW::Shorten modules."
---

<p>WWW::Shorten::UserAgent – LWP::UserAgent subclass for WWW::Shorten modules.</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use WWW::Shorten::UserAgent;
  use Try::Tiny qw(try catch);
  my $ua = WWW::Shorten::UserAgent-&gt;new;
  my $resp = try {
    $ua-&gt;get($url);
  }
  catch {
    warn "Uh oh: $_";
    return undef;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Subclass of LWP::UserAgent which works the same way as the superclass except that it throws an exception if the &quot;get&quot; or &quot;post&quot; method returns an error.</p>
<p>See LWP::UserAgent for the full documentation.</p> <h2>METHODS</h2> <h3>get</h3>
<p>Makes an HTTP GET request and throws an exception on error.</p> <h3>post</h3>
<p>Makes an HTTP POST request and throws an exception on error.</p> <h2>AUTHOR</h2>
<p>Dave Cross &lt;dave@mag-sol.com&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) Magnum Solutions Ltd., 2012. All rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>SEE ALSO</h2>
<p>WWW::Shorten</p>
