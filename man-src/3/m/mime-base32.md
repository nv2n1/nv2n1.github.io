---
title: "MIME::Base32(3)"
name: "mime-base32"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-base32/"
description: "MIME::Base32 – Base32 encoder and decoder"
---

<p>MIME::Base32 – Base32 encoder and decoder</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use MIME::Base32;
    my $encoded = encode_base32('Aladdin: open sesame');
    my $decoded = decode_base32($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module is for encoding/decoding data much the way that MIME::Base64 does.</p>
<p>Prior to version 1.0, MIME::Base32 used the &quot;base32hex&quot; (or &quot;[0-9A-V]&quot;) encoding and decoding methods by default. If you need to maintain that behavior, please call &quot;encode_base32hex&quot; or &quot;decode_base32hex&quot; functions directly.</p>
<p>Now, in accordance with RFC-3548, Section 5 &lt;https://tools.ietf.org/html/rfc3548#section-5&gt;, MIME::Base32 uses the &quot;encode_base32&quot; and &quot;decode_base32&quot; functions by default.</p> <h2>FUNCTIONS</h2>
<p>The following primary functions are provided:</p> <h3>decode</h3>
<p>Synonym for &quot;decode_base32&quot;</p> <h3>decode_rfc3548</h3>
<p>Synonym for &quot;decode_base32&quot;</p> <h3>decode_base32</h3>
<pre>    my $string = decode_base32($encoded_data);
</pre>
<p>Decode some encoded data back into a string of text or binary data.</p> <h3>decode_09AV</h3>
<p>Synonym for &quot;decode_base32hex&quot;</p> <h3>decode_base32hex</h3>
<pre>    my $string_or_binary_data = MIME::Base32::decode_base32hex($encoded_data);
</pre>
<p>Decode some encoded data back into a string of text or binary data.</p> <h3>encode</h3>
<p>Synonym for &quot;encode_base32&quot;</p> <h3>encode_rfc3548</h3>
<p>Synonym for &quot;encode_base32&quot;</p> <h3>encode_base32</h3>
<pre>    my $encoded = encode_base32(&quot;some string&quot;);
</pre>
<p>Encode a string of text or binary data.</p> <h3>encode_09AV</h3>
<p>Synonym for &quot;encode_base32hex&quot;</p> <h3>encode_base32hex</h3>
<pre>    my $encoded = MIME::Base32::encode_base32hex(&quot;some string&quot;);
</pre>
<p>Encode a string of text or binary data. This uses the &quot;hex&quot; (or &quot;[0-9A-V]&quot;) method.</p> <h2>AUTHORS</h2>
<p>Jens Rehsack - &lt;rehsack@cpan.org&gt; - Current maintainer</p>
<p>Chase Whitener</p>
<p>Daniel Peder - sponsored by Infoset s.r.o., Czech Republic <br/> - &lt;Daniel.Peder@InfoSet.COM&gt; http://www.infoset.com - Original author</p> <h2>BUGS</h2>
<p>Before reporting any new issue, bug or alike, please check &lt;https://rt.cpan.org/Dist/Display.html?Queue=MIME-Base32&gt;, &lt;https://github.com/perl5-utils/MIME-Base32/issues&gt; or &lt;https://github.com/perl5-utils/MIME-Base32/pulls&gt;, respectively, whether the issue is already reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-mime-base32 at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/NoAuth/ReportBug.html?Queue=MIME-Base32&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Any and all criticism, bug reports, enhancements, fixes, etc. are appreciated.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MIME::Base32
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=MIME-Base32&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MIME-Base32&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/MIME-Base32&gt;</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE INFORMATION</h2>
<p>Copyright (c) 2003-2010 Daniel Peder. All rights reserved. Copyright (c) 2015-2016 Chase Whitener. All rights reserved. Copyright (c) 2016 Jens Rehsack. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>MIME::Base64, RFC-3548 &lt;https://tools.ietf.org/html/rfc3548#section-5&gt;</p>
