---
title: "Encode::IMAPUTF7(3)"
name: "encode-imaputf7"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-imaputf7/"
description: "Encode::IMAPUTF7 – modification of UTF-7 encoding for IMAP"
---

<p>Encode::IMAPUTF7 – modification of UTF-7 encoding for IMAP</p> <h2>VERSION</h2>
<p>version 1.07</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/;
    use Encode::IMAPUTF7;
    print encode('IMAP-UTF-7', 'Répertoire');
    print decode('IMAP-UTF-7', 'R&amp;AOk-pertoire');</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ABSTRACT</h2>
<p>IMAP mailbox names are encoded in a modified UTF-7 when names contains international characters outside of the printable ASCII range. The modified UTF-7 encoding is defined in RFC2060 (section 5.1.3).</p> <h3>RFC2060 - section 5.1.3 - Mailbox International Naming Convention</h3>
<p>By convention, international mailbox names are specified using a modified version of the UTF-7 encoding described in [UTF-7]. The purpose of these modifications is to correct the following problems with UTF-7:</p>
<dl> 
<dt>1.</dt> 
<dd>UTF-7 uses the &quot;+&quot; character for shifting; this conflicts with the common use of &quot;+&quot; in mailbox names, in particular USENET newsgroup names.</dd> 
<dt>2.</dt> 
<dd>UTF-7's encoding is BASE64 which uses the &quot;/&quot; character; this conflicts with the use of &quot;/&quot; as a popular hierarchy delimiter.</dd> 
<dt>3.</dt> 
<dd>UTF-7 prohibits the unencoded usage of &quot;\&quot;; this conflicts with the use of &quot;\&quot; as a popular hierarchy delimiter.</dd> 
<dt>4.</dt> 
<dd>UTF-7 prohibits the unencoded usage of &quot;~&quot;; this conflicts with the use of &quot;~&quot; in some servers as a home directory indicator.</dd> 
<dt>5.</dt> 
<dd>UTF-7 permits multiple alternate forms to represent the same string; in particular, printable US-ASCII chararacters can be represented in encoded form.</dd>
</dl>
<p>In modified UTF-7, printable US-ASCII characters except for &quot;&amp;&quot; represent themselves; that is, characters with octet values 0x20-0x25 and 0x27-0x7e. The character &quot;&amp;&quot; (0x26) is represented by the two-octet sequence &quot;&amp;-&quot;.</p>
<p>All other characters (octet values 0x00-0x1f, 0x7f-0xff, and all Unicode 16-bit octets) are represented in modified BASE64, with a further modification from [UTF-7] that &quot;,&quot; is used instead of &quot;/&quot;. Modified BASE64 MUST NOT be used to represent any printing US-ASCII character which can represent itself.</p>
<p>&quot;&amp;&quot; is used to shift to modified BASE64 and &quot;-&quot; to shift back to US- ASCII. All names start in US-ASCII, and MUST end in US-ASCII (that is, a name that ends with a Unicode 16-bit octet MUST end with a &quot;- &quot;).</p>
<p>For example, here is a mailbox name which mixes English, Japanese, and Chinese text: &quot;~peter/mail/&amp;ZeVnLIqe-/&amp;U,BTFw-&quot;</p> <h2>AUTHOR</h2>
<p>Sava Chankov &lt;sava@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Sava Chankov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
