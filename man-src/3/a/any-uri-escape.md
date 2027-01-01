---
title: "Any::URI::Escape(3)"
name: "any-uri-escape"
section: "3"
letter: "a"
url: "/docs/linux/man/3-any-uri-escape/"
description: "Any::URI::Escape – Load URI::Escape::XS preferentially over URI::Escape"
---

<p>Any::URI::Escape – Load URI::Escape::XS preferentially over URI::Escape</p> <h2>SYNOPSIS</h2>
<pre><code>  use Any::URI::Escape;
  $escaped_url = uri_escape($url);
  # URI::Escape::XS will be used instead of URI::Escape if it is installed.</code></pre><h2>DESCRIPTION</h2>
<p>URI::Escape is great, but URI::Escape::XS is faster. This module loads URI::Escape::XS and imports the two most common methods if XS is installed.</p>
<p>The insides of this module aren't completely shaken out yet, so patches welcome.</p> <h2>SEE ALSO</h2>
<p>URI::Escape</p>
<p>URI::Escape::XS</p> <h2>AUTHOR</h2>
<p>Fred Moyer, &lt;fred@redhotpenguin.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Fred Moyer</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.12.0 or, at your option, any later version of Perl 5 you may have available.</p>
