---
title: "Encode::MIME::EncWords(3)"
name: "encode-mime-encwords"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-mime-encwords/"
description: "Encode::MIME::EncWords – MIME 'B' and 'Q' header encoding (alternative)"
---

<p>Encode::MIME::EncWords -- MIME 'B' and 'Q' header encoding (alternative)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::MIME::EncWords;
    use Encode qw/encode decode/;
    
    # decode header:
    $utf8   = decode('MIME-EncWords', $header);
    
    # encode header with default charset, UTF-8:
    $header = encode('MIME-EncWords', $utf8);
    
    # encode header with another charset:
    Encode::MIME::EncWords-&gt;config(Charset =&gt; 'GB2312');
    $header = encode('MIME-EncWords', $utf8);</code></pre><h2>ABSTRACT</h2>
<p>This module implements MIME header encoding described in RFC 2047. There are three variant encoding names and one shorthand special to a charset:</p>

<pre>  Encoding name              Result of encode()     Comment
  -------------------------------------------------------------------
  MIME-EncWords              (auto-detect B or Q)
  MIME-EncWords-B            =?XXXX?B?...?=         Default is UTF-8.
  MIME-EncWords-Q            =?XXXX?Q?...?=                ,,
  MIME-EncWords-ISO_2022_JP  =?ISO-2022-JP?B?...?=
</pre>
<p>All encodings generate the same result by <b>decode()</b>.</p> <h2>DESCRIPTION</h2>
<p>This module is intended to be an alternative of &quot;MIME-*&quot; encodings provided by Encode::MIME::Header core module. To find out how to use this module in detail, see Encode.</p> <h3>Module specific feature</h3>
<dl> 
<dt>config(KEY =&gt; VALUE, ...);</dt> 
<dd><i>Class method.</i> Set options by KEY =&gt; VALUE pairs. Following options are available.</dd>
</dl> <dl> 
<dt>Charset</dt> 
<dd>[encode] Name of character set by which data elements will be converted. Default is &quot;UTF-8&quot;. On &quot;MIME-EncWords-ISO_2022_JP&quot; it is fixed to &quot;ISO-2022-JP&quot;.</dd> 
<dt>Detect7bit</dt> 
<dd>[decode/encode] Try to detect 7-bit charset on unencoded portions. Default is &quot;YES&quot;.</dd> 
<dt>Field</dt> 
<dd>[encode] Name of the header field which will be considered on the first line of encoded result in its length. Default is &quot;undef&quot;.</dd> 
<dt>Mapping</dt> 
<dd>[decode/encode] Specify mappings actually used for charset names. Default is &quot;EXTENDED&quot;.</dd> 
<dt>MaxLineLen</dt> 
<dd>[encode] Maximum line length excluding newline. Default is 76.</dd> 
<dt>Minimal</dt> 
<dd>[encode] Whether to do minimal encoding or not. Default is &quot;YES&quot;.</dd>
</dl> <p>For more details about options see MIME::EncWords.</p> <h2>CAVEAT</h2>
<ul> <li>The encoding modules for MIME header encoding are not the magic porridge pot to cook complex header fields properly. <p>To decode address header fields (From:, To:, ...), at first parse mailbox-list; then decode each element by encoding module. To encode them, at first encode each element by encoding module; then construct mailbox-list of encoded elements. To construct or parse mailbox-list, some modules such as Mail::Address may be used.</p> </li> <li>Lines are delimited with LF (&quot;\n&quot;). RFC5322 states that lines in Internet messages are delimited with CRLF (&quot;\r\n&quot;).</li>
</ul> <h2>BUGS</h2>
<p>Please report bugs or buggy behaviors to developer.</p>
<p>CPAN Request Tracker: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MIME-EncWords&gt;.</p> <h2>VERSION</h2>
<p>Consult $VERSION variable.</p>
<p><b>This is experimental release</b>. Features might be changed in the near future.</p>
<p>Development versions of this package may be found at &lt;http://hatuka.nezumi.nu/repos/MIME-EncWords/&gt;.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::MIME::Header, MIME::EncWords.</p>
<p>RFC 2047 <i>MIME (Multipurpose Internet Mail Extensions) Part Three:</i> <i>Message Header Extensions for Non-ASCII Text</i>.</p> <h2>AUTHOR</h2>
<p>Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Hatuka*nezumi - IKEDA Soji.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
