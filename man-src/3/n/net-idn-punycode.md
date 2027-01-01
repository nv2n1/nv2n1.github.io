---
title: "Net::IDN::Punycode(3)"
name: "net-idn-punycode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-idn-punycode/"
description: "Net::IDN::Punycode – A Bootstring encoding of Unicode for IDNA (RFC 3492)"
---

<p>Net::IDN::Punycode – A Bootstring encoding of Unicode for IDNA (RFC 3492)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IDN::Punycode qw(:all);
  $punycode = encode_punycode($unicode);
  $unicode  = decode_punycode($punycode);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Punycode encoding, and only the Punycode encoding.</p>
<p>This module does not implement any other steps required for converting internationalized domain names (IDNs) to and from ASCII. In particular, it does not do any string preparation as specified by <i>Nameprep</i>/<i>IDNA2008</i>/<i>PRECIS</i> and does not add nor remove the ACE prefix (&quot;xn--&quot;). Thus, use Net::IDN::Encode if you want to convert domain names.</p>
<p>Punycode is an instance of a more general algorithm called Bootstring, which allows strings composed from a small set of &quot;basic&quot; code points to uniquely represent any string of code points drawn from a larger set. Punycode is Bootstring with particular parameter values appropriate for IDNA.</p> <h2>WARNING</h2>
<p>You may be tempted to use this module directly and add/remove the ACE prefix (&quot;xn--&quot;) in your code for performance reasons. Usually, this is not a good idea. If you convert domain labels (or other strings) without proper preparation, you may end up with an ASCII encoding that is not interoperable or even poses security issues due to spoofing.</p>
<p>Even if you think that your domain names are valid and already mapped to the correct form, this may not be true. For example, some environments might automatically convert your perfectly valid domain names to a different but equivalent Unicode normalization form (e.g., NFD instead of NFC), which already breaks IDNA.</p> <h2>FUNCTIONS</h2>
<p>No functions are exported by default. You can use the tag &quot;:all&quot; or import them individually.</p>
<p>The following functions are available:</p>
<dl> 
<dt>encode_punycode($input)</dt> 
<dd>Encodes $input with Punycode and returns the result. <p>This function will throw an exception on invalid/unencodable input.</p> </dd> 
<dt>decode_punycode($input)</dt> 
<dd>Decodes $input with Punycode and returns the result. <p>This function will throw an exception on invalid input.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt; (versions 0.01 to 0.02)</p>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt; (versions 1.000 and higher)</p> <h2>LICENSE</h2>
<p>Copyright 2002-2004 Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Copyright 2007-2014 Claus Färber &lt;CFAERBER@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>RFC 3492 (&lt;http://www.ietf.org/rfc/rfc3492.txt&gt;), IETF::ACE, Convert::RACE</p>
