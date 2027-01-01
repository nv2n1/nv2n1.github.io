---
title: "MIME::Words(3)"
name: "mime-words"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-words/"
description: "MIME::Words – deal with RFC 2047 encoded words"
---

<p>MIME::Words – deal with RFC 2047 encoded words</p> <h2>SYNOPSIS</h2>
<p>Before reading further, you should see MIME::Tools to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><pre><code>    use MIME::Words qw(:all);
    ### Decode the string into another string, forgetting the charsets:
    $decoded = decode_mimewords(
          'To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;',
          );
    ### Split string into array of decoded [DATA,CHARSET] pairs:
    @decoded = decode_mimewords(
          'To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;',
          );
    ### Encode a single unsafe word:
    $encoded = encode_mimeword("\xABFran\xE7ois\xBB");
    ### Encode a string, trying to find the unsafe words inside it:
    $encoded = encode_mimewords("Me and \xABFran\xE7ois\xBB in town");</code></pre><h2>DESCRIPTION</h2>
<p>Fellow Americans, you probably won't know what the hell this module is for. Europeans, Russians, et al, you probably do. &quot;:-)&quot;.</p>
<p>For example, here's a valid MIME header you might get:</p>

<pre>      From: =?US-ASCII?Q?Keith_Moore?= &lt;moore@cs.utk.edu&gt;
      To: =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;
      CC: =?ISO-8859-1?Q?Andr=E9_?= Pirard &lt;PIRARD@vm1.ulg.ac.be&gt;
      Subject: =?ISO-8859-1?B?SWYgeW91IGNhbiByZWFkIHRoaXMgeW8=?=
       =?ISO-8859-2?B?dSB1bmRlcnN0YW5kIHRoZSBleGFtcGxlLg==?=
       =?US-ASCII?Q?.._cool!?=
</pre>
<p>The fields basically decode to (sorry, I can only approximate the Latin characters with 7 bit sequences /o and 'e):</p>

<pre>      From: Keith Moore &lt;moore@cs.utk.edu&gt;
      To: Keld J/orn Simonsen &lt;keld@dkuug.dk&gt;
      CC: Andr'e  Pirard &lt;PIRARD@vm1.ulg.ac.be&gt;
      Subject: If you can read this you understand the example... cool!
</pre> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>decode_mimewords ENCODED</dt> 
<dd><i>Function.</i> Go through the string looking for RFC 2047-style &quot;Q&quot; (quoted-printable, sort of) or &quot;B&quot; (base64) encoding, and decode them. <p><b>In an array context,</b> splits the ENCODED string into a list of decoded &quot;[DATA, CHARSET]&quot; pairs, and returns that list. Unencoded data are returned in a 1-element array &quot;[DATA]&quot;, giving an effective CHARSET of &quot;undef&quot;.</p>  <pre>    $enc = '=?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;';
    foreach (decode_mimewords($enc)) {
        print &quot;&quot;, ($_-&gt;[1] || 'US-ASCII'), &quot;: &quot;, $_-&gt;[0], &quot;\n&quot;;
    }
    </pre> <p><b>In a scalar context,</b> joins the &quot;data&quot; elements of the above list together, and returns that. <i>Warning: this is information-lossy,</i> and probably <i>not</i> what you want, but if you know that all charsets in the ENCODED string are identical, it might be useful to you. (Before you use this, please see &quot;unmime&quot; in MIME::WordDecoder, which is probably what you want.)</p> <p>In the event of a syntax error, $@ will be set to a description of the error, but parsing will continue as best as possible (so as to get <i>something</i> back when decoding headers). $@ will be false if no error was detected.</p> <p>Any arguments past the ENCODED string are taken to define a hash of options:</p> </dd> 
<dt>encode_mimeword RAW, [ENCODING], [CHARSET]</dt> 
<dd><i>Function.</i> Encode a single RAW &quot;word&quot; that has unsafe characters. The &quot;word&quot; will be encoded in its entirety.  <pre>    ### Encode &quot;&lt;&lt;Franc,ois&gt;&gt;&quot;:
    $encoded = encode_mimeword(&quot;\xABFran\xE7ois\xBB&quot;);
    </pre> <p>You may specify the ENCODING (&quot;Q&quot; or &quot;B&quot;), which defaults to &quot;Q&quot;. You may specify the CHARSET, which defaults to &quot;iso-8859-1&quot;.</p> </dd> 
<dt>encode_mimewords RAW, [OPTS]</dt> 
<dd><i>Function.</i> Given a RAW string, try to find and encode all &quot;unsafe&quot; sequences of characters:  <pre>    ### Encode a string with some unsafe &quot;words&quot;:
    $encoded = encode_mimewords(&quot;Me and \xABFran\xE7ois\xBB&quot;);
    </pre> <p>Returns the encoded string. Any arguments past the RAW string are taken to define a hash of options:</p> </dd>
</dl> <dl> 
<dt>Charset</dt> 
<dd>Encode all unsafe stuff with this charset. Default is 'ISO-8859-1', a.k.a. &quot;Latin-1&quot;.</dd> 
<dt>Encoding</dt> 
<dd>The encoding to use, &quot;q&quot; or &quot;b&quot;. The default is &quot;q&quot;.</dd>
</dl> <p><b>Warning:</b> this is a quick-and-dirty solution, intended for character sets which overlap ASCII. <b>It does not comply with the RFC 2047</b> <b>rules regarding the use of encoded words in message headers</b>. You may want to roll your own variant, using encode_mimeword(), for your application. <i>Thanks to Jan Kasprzak for reminding me about this problem.</i></p> <h2>SEE ALSO</h2>
<p>MIME::Base64, MIME::QuotedPrint, MIME::Tools</p>
<p>For other implementations of this or similar functionality (particularly, ones with proper UTF8 support), see:</p>
<p>Encode::MIME::Header, MIME::EncWords, MIME::AltWords</p>
<p>At some future point, one of these implementations will likely replace MIME::Words and MIME::Words will become deprecated.</p> <h2>NOTES</h2>
<p>Exports its principle functions by default, in keeping with MIME::Base64 and MIME::QuotedPrint.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Thanks also to...</p>

<pre>      Kent Boortz        For providing the idea, and the baseline
                         RFC-1522-decoding code!
      KJJ at PrimeNet    For requesting that this be split into
                         its own module.
      Stephane Barizien  For reporting a nasty bug.
</pre>
