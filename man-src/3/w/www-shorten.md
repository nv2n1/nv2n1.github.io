---
title: "WWW::Shorten(3)"
name: "www-shorten"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-shorten/"
description: "WWW::Shorten – Interface to URL shortening sites."
---

<p>WWW::Shorten – Interface to URL shortening sites.</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/env perl
  use strict;
  use warnings;
  use WWW::Shorten 'TinyURL'; # Recommended
  # use WWW::Shorten 'Bitly'; # or one of the others
  # Individual modules have have their own syntactic variations.
  # See the documentation for the particular module you intend to use for details
  my $url = 'https://metacpan.org/pod/WWW::Shorten';
  my $short_url = makeashorterlink($url);
  my $long_url  = makealongerlink($short_url);
  # - OR -
  # If you don't like the long function names:
  use WWW::Shorten 'TinyURL', ':short';
  my $short_url = short_link($url);
  my $long_url = long_link( $short_url );</code></pre><h2>DESCRIPTION</h2>
<p>A Perl interface to various services that shorten URLs. These sites maintain databases of long URLs, each of which has a unique identifier.</p> <h2>DEPRECATION NOTICE</h2>
<p>The following shorten services have been deprecated as the endpoints no longer exist or function:</p>
<ul> <li>WWW::Shorten::LinkToolbot</li> <li>WWW::Shorten::Linkz</li> <li>WWW::Shorten::MakeAShorterLink</li> <li>WWW::Shorten::Metamark</li> <li>WWW::Shorten::TinyClick</li> <li>WWW::Shorten::Tinylink</li> <li>WWW::Shorten::Qurl</li> <li>WWW::Shorten::Qwer</li>
</ul>
<p>When version 3.100 is released, these deprecated services will not be part of the distribution.</p> <h2>SHORTEN APP</h2>
<p>A very simple program called <i>shorten</i> is supplied in the distribution's <i>bin</i> folder. This program takes a URL and gives you a shortened version of it.</p> <h2>BUGS, REQUESTS, COMMENTS</h2>
<p>Please submit any issues &lt;https://github.com/p5-shorten/www-shorten/issues&gt; you might have. We appreciate all help, suggestions, noted problems, and especially patches.</p>
<p>* If you know of a shorten service that we don't already have, make your own service and release it as a separate module, like WWW::Shorten::Googl or WWW::Shorten::Bitly. Alternatively, you can let us know and we'll be happy to work it up for you.</p> <h2>AUTHOR</h2>
<p>Iain Truskett &quot;spoon@cpan.org&quot;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Page -- for the original LWP hacking on which Dave based his code.</li> <li>Ask Bjoern Hansen -- providing WWW::Shorten::Metamark</li> <li>Chase Whitener &quot;capoeirab@cpan.org&quot;</li> <li>Dave Cross dave@perlhacks.com -- Authored WWW::MakeAShorterLink on which this was based</li> <li>Eric Hammond -- writing WWW::Shorten::NotLong</li> <li>Jon and William (wjr) -- smlnk services</li> <li>Kazuhiro Osawa &quot;yappo@cpan.org&quot;</li> <li>Kevin Gilbertson (Gilby) -- TinyURL API information</li> <li>Martin Thurn -- bug fixes</li> <li>Matt Felsen (mattf) -- shorter function names</li> <li>Neil Bowers &quot;neilb@cpan.org&quot;</li> <li>PJ Goodwin -- code for WWW::Shorten::OneShortLink</li> <li>Shashank Tripathi &quot;shank@shank.com&quot; -- for providing WWW::Shorten::SnipURL</li> <li>Simon Batistoni -- giving the `makealongerlink` idea to Dave.</li> <li>Everyone else we might have missed.</li>
</ul>
<p>In 2004 Dave Cross took over the maintenance of this distribution following the death of Iain Truskett.</p>
<p>In 2016, Chase Whitener took over the maintenance of this distribution.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2002 by Iain Truskett.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CGI::Shorten, WWW::Shorten::Simple</p>
