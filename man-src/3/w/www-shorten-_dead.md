---
title: "WWW::Shorten::_dead(3)"
name: "www-shorten-_dead"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-shorten-_dead/"
description: "WWW::Shorten::_dead – Where dead link-shortening services go"
---

<p>WWW::Shorten::_dead – Where dead link-shortening services go</p> <h2>SYNOPSIS</h2>
<pre><code>  # just change your service to look like this:
  package WWW::Shorten::SomeDeadService;
  use strict;
  use warnings;
  our $VERSION = '1.001';
  $VERSION = eval $VERSION;
  # ensure a common error message will be given to the user
  require WWW::Shorten::_dead;
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This is just a module that we use for link-shortening services that we used to support but which no longer exist.</p> <h2>AUTHOR</h2>
<p>Iain Truskett &lt;spoon@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>WWW::Shorten</p>
