---
title: "WWW::Finger::BitworkingFingerProtocol(3)"
name: "www-finger-bitworkingfingerprotocol"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-finger-bitworkingfingerprotocol/"
description: "WWW::Finger::BitworkingFingerProtocol – WWW::Finger module for Joe Gregorio's finger protocol"
---

<p>WWW::Finger::BitworkingFingerProtocol – WWW::Finger module for Joe Gregorio's finger protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Finger;
  my $finger = WWW::Finger-&gt;new("joe@example.com");
  if (defined $finger)
  {
    print $finger-&gt;openid . "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an alternative finger proposal by Joe Gregorio.</p>
<p>Additional methods (other than standard WWW::Finger):</p>
<ul> <li>&quot;openid&quot; - returns the person's OpenID.</li> <li>&quot;dictionary&quot; - returns a hashref of key-value pairs from their profile</li>
</ul> <h2>SEE ALSO</h2>
<p>WWW::Finger.</p>
<p>&lt;http://bitworking.org/news/2010/01/webfinger&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2010-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
