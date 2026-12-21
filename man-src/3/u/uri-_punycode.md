---
title: "URI::_punycode(3)"
name: "uri-_punycode"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-_punycode/"
description: "URI::_punycode – encodes Unicode string in Punycode"
---

<p>URI::_punycode – encodes Unicode string in Punycode</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use utf8;
  use URI::_punycode qw(encode_punycode decode_punycode);
  # encode a unicode string
  my $punycode = encode_punycode('http://☃.net'); # http://.net-xc8g
  $punycode = encode_punycode('bücher'); # bcher-kva
  $punycode = encode_punycode('他们为什么不说中文'); # ihqwcrb4cv8a8dqg056pqjye
  # decode a punycode string back into a unicode string
  my $unicode = decode_punycode('http://.net-xc8g'); # http://☃.net
  $unicode = decode_punycode('bcher-kva'); # bücher
  $unicode = decode_punycode('ihqwcrb4cv8a8dqg056pqjye'); # 他们为什么不说中文</code></pre><h2>DESCRIPTION</h2>
<p>URI::_punycode is a module to encode / decode Unicode strings into Punycode &lt;https://tools.ietf.org/html/rfc3492&gt;, an efficient encoding of Unicode for use with IDNA &lt;https://tools.ietf.org/html/rfc5890&gt;.</p> <h2>FUNCTIONS</h2>
<p>All functions throw exceptions on failure. You can &quot;catch&quot; them with Syntax::Keyword::Try or Try::Tiny. The following functions are exported by default.</p> <h3>encode_punycode</h3>
<pre>  my $punycode = encode_punycode('http://☃.net');  # http://.net-xc8g
  $punycode = encode_punycode('bücher'); # bcher-kva
  $punycode = encode_punycode('他们为什么不说中文') # ihqwcrb4cv8a8dqg056pqjye
</pre>
<p>Takes a Unicode string (UTF8-flagged variable) and returns a Punycode encoding for it.</p> <h3>decode_punycode</h3>
<pre>  my $unicode = decode_punycode('http://.net-xc8g'); # http://☃.net
  $unicode = decode_punycode('bcher-kva'); # bücher
  $unicode = decode_punycode('ihqwcrb4cv8a8dqg056pqjye'); # 他们为什么不说中文
</pre>
<p>Takes a Punycode encoding and returns original Unicode string.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;<i>miyagawa@bulknews.net</i>&gt; is the author of IDNA::Punycode which was the basis for this module.</p> <h2>SEE ALSO</h2>
<p>IDNA::Punycode, RFC 3492 &lt;https://tools.ietf.org/html/rfc3492&gt;, RFC 5891 &lt;https://tools.ietf.org/html/rfc5891&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
