---
title: "MIME::EncWords(3)"
name: "mime-encwords"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-encwords/"
description: "MIME::EncWords – deal with RFC 2047 encoded words (improved)"
---

<p>MIME::EncWords – deal with RFC 2047 encoded words (improved)</p> <h2>SYNOPSIS</h2>
<p>MIME::EncWords is aimed to be another implimentation of MIME::Words so that it will achieve more exact conformance with RFC 2047 (formerly RFC 1522) specifications. Additionally, it contains some improvements. Following synopsis and descriptions are inherited from its inspirer, then added descriptions on improvements (**) or changes and clarifications (*).</p><p>Before reading further, you should see MIME::Tools to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><pre><code>    use MIME::EncWords qw(:all);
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
</pre>
<p><b>Supplement</b>: Fellow Americans, Europeans, you probably won't know what the hell this module is for. East Asians, et al, you probably do. &quot;(^_^)&quot;.</p>
<p>For example, here's a valid MIME header you might get:</p>

<pre>      Subject: =?EUC-KR?B?sNTAuLinKGxhemluZXNzKSwgwvzB9ri7seIoaW1w?=
       =?EUC-KR?B?YXRpZW5jZSksILGzuLgoaHVicmlzKQ==?=
</pre>
<p>The fields basically decode to (sorry, I cannot approximate the non-Latin multibyte characters with any 7 bit sequences):</p>

<pre>      Subject: ???(laziness), ????(impatience), ??(hubris)
</pre> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>decode_mimewords ENCODED, [OPTS...]</dt> 
<dd><i>Function.</i> Go through the string looking for RFC 2047-style &quot;Q&quot; (quoted-printable, sort of) or &quot;B&quot; (base64) encoding, and decode them. <p><b>In an array context,</b> splits the ENCODED string into a list of decoded &quot;[DATA, CHARSET]&quot; pairs, and returns that list. Unencoded data are returned in a 1-element array &quot;[DATA]&quot;, giving an effective CHARSET of &quot;undef&quot;.</p>  <pre>    $enc = '=?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?= &lt;keld@dkuug.dk&gt;';
    foreach (decode_mimewords($enc)) {
        print &quot;&quot;, ($_[1] || 'US-ASCII'), &quot;: &quot;, $_[0], &quot;\n&quot;;
    }
    </pre> <p><b>**</b> However, adjacent encoded-words with same charset will be concatenated to handle multibyte sequences safely.</p> <p><b>**</b> Language information defined by RFC2231, section 5 will be additional third element, if any.</p> <p><b>*</b> Whitespaces surrounding unencoded data will not be stripped so that compatibility with MIME::Words will be ensured.</p> <p><b>In a scalar context,</b> joins the &quot;data&quot; elements of the above list together, and returns that. <i>Warning: this is information-lossy,</i> and probably <i>not</i> what you want, but if you know that all charsets in the ENCODED string are identical, it might be useful to you. (Before you use this, please see &quot;unmime&quot; in MIME::WordDecoder, which is probably what you want.) <b>**</b> See also &quot;Charset&quot; option below.</p> <p>In the event of a syntax error, $@ will be set to a description of the error, but parsing will continue as best as possible (so as to get <i>something</i> back when decoding headers). $@ will be false if no error was detected.</p> <p><b>*</b> Malformed encoded-words will be kept encoded. In this case $@ will be set.</p> <p>Any arguments past the ENCODED string are taken to define a hash of options. <b>**</b> When Unicode/multibyte support is disabled (see &quot;USE_ENCODE&quot; in MIME::Charset), these options will not have any effects.</p> </dd>
</dl> <dl> 
<dt>Charset <b>**</b></dt> 
<dd>Name of character set by which data elements in scalar context will be converted. The default is no conversion. If this option is specified as special value &quot;_UNICODE_&quot;, returned value will be Unicode string. <p><b>Note</b>: This feature is still information-lossy, <i>except</i> when &quot;_UNICODE_&quot; is specified.</p> </dd> 
<dt>Detect7bit <b>**</b></dt> 
<dd>Try to detect 7-bit charset on unencoded portions. Default is &quot;YES&quot;.</dd> 
<dt>Mapping <b>**</b></dt> 
<dd>In scalar context, specify mappings actually used for charset names. &quot;EXTENDED&quot; uses extended mappings. &quot;STANDARD&quot; uses standardized strict mappings. Default is &quot;EXTENDED&quot;.</dd>
</dl> 
<dl> 
<dt>encode_mimeword RAW, [ENCODING], [CHARSET]</dt> 
<dd><i>Function.</i> Encode a single RAW &quot;word&quot; that has unsafe characters. The &quot;word&quot; will be encoded in its entirety.  <pre>    ### Encode &quot;&lt;&lt;Franc,ois&gt;&gt;&quot;:
    $encoded = encode_mimeword(&quot;\xABFran\xE7ois\xBB&quot;);
    </pre> <p>You may specify the ENCODING (&quot;Q&quot; or &quot;B&quot;), which defaults to &quot;Q&quot;. <b>**</b> You may also specify it as ``special'' value: &quot;S&quot; to choose shorter one of either &quot;Q&quot; or &quot;B&quot;.</p> <p>You may specify the CHARSET, which defaults to &quot;iso-8859-1&quot;.</p> <p><b>*</b> Spaces will be escaped with ``_'' by &quot;Q&quot; encoding.</p> </dd> 
<dt>encode_mimewords RAW, [OPTS]</dt> 
<dd><i>Function.</i> Given a RAW string, try to find and encode all &quot;unsafe&quot; sequences of characters:  <pre>    ### Encode a string with some unsafe &quot;words&quot;:
    $encoded = encode_mimewords(&quot;Me and \xABFran\xE7ois\xBB&quot;);
    </pre> <p>Returns the encoded string.</p> <p><b>**</b> RAW may be a Unicode string when Unicode/multibyte support is enabled (see &quot;USE_ENCODE&quot; in MIME::Charset). Furthermore, RAW may be a reference to that returned by &quot;decode_mimewords&quot; on array context. In latter case &quot;Charset&quot; option (see below) will be overridden (see also a note below).</p> <p><b>Note</b>: <b>*</b> When RAW is an arrayref, adjacent encoded-words (i.e. elements having non-ASCII charset element) are concatenated. Then they are split taking care of character boundaries of multibyte sequences when Unicode/multibyte support is enabled. Portions for unencoded data should include surrounding whitespace(s), or they will be merged into adjoining encoded-word(s).</p> <p>Any arguments past the RAW string are taken to define a hash of options:</p> </dd>
</dl> <dl> 
<dt>Charset</dt> 
<dd>Encode all unsafe stuff with this charset. Default is 'ISO-8859-1', a.k.a. &quot;Latin-1&quot;.</dd> 
<dt>Detect7bit <b>**</b></dt> 
<dd>When &quot;Encoding&quot; option (see below) is specified as &quot;a&quot; and &quot;Charset&quot; option is unknown, try to detect 7-bit charset on given RAW string. Default is &quot;YES&quot;. When Unicode/multibyte support is disabled, this option will not have any effects (see &quot;USE_ENCODE&quot; in MIME::Charset).</dd> 
<dt>Encoding</dt> 
<dd>The encoding to use, &quot;q&quot; or &quot;b&quot;. <b>**</b> You may also specify ``special'' values: &quot;a&quot; will automatically choose recommended encoding to use (with charset conversion if alternative charset is recommended: see MIME::Charset); &quot;s&quot; will choose shorter one of either &quot;q&quot; or &quot;b&quot;. <b>Note</b>: <b>*</b> As of release 1.005, The default was changed from &quot;q&quot; (the default on MIME::Words) to &quot;a&quot;.</dd> 
<dt>Field</dt> 
<dd>Name of the mail field this string will be used in. <b>**</b> Length of mail field name will be considered in the first line of encoded header.</dd> 
<dt>Folding <b>**</b></dt> 
<dd>A Sequence to fold encoded lines. The default is &quot;\n&quot;. If empty string &quot;&quot; is specified, encoded-words exceeding line length (see &quot;MaxLineLen&quot; below) will be split by SPACE. <p><b>Note</b>: <b>*</b> Though RFC 5322 (formerly RFC 2822) states that the lines in Internet messages are delimited by CRLF (&quot;\r\n&quot;), this module chose LF (&quot;\n&quot;) as a default to keep backward compatibility. When you use the default, you might need converting newlines before encoded headers are thrown into session.</p> </dd> 
<dt>Mapping <b>**</b></dt> 
<dd>Specify mappings actually used for charset names. &quot;EXTENDED&quot; uses extended mappings. &quot;STANDARD&quot; uses standardized strict mappings. The default is &quot;EXTENDED&quot;. When Unicode/multibyte support is disabled, this option will not have any effects (see &quot;USE_ENCODE&quot; in MIME::Charset).</dd> 
<dt>MaxLineLen <b>**</b></dt> 
<dd>Maximum line length excluding newline. The default is 76. Negative value means unlimited line length (as of release 1.012.3).</dd> 
<dt>Minimal <b>**</b></dt> 
<dd>Takes care of natural word separators (i.e. whitespaces) in the text to be encoded. If &quot;NO&quot; is specified, this module will encode whole text (if encoding needed) not regarding whitespaces; encoded-words exceeding line length will be split based only on their lengths. Default is &quot;YES&quot; by which minimal portions of text are encoded. If &quot;DISPNAME&quot; is specified, portions including special characters described in RFC5322 (formerly RFC2822, RFC822) address specification (section 3.4) are also encoded. This is useful for encoding display-name of address fields. <p><b>Note</b>: As of release 0.040, default has been changed to &quot;YES&quot; to ensure compatibility with MIME::Words. On earlier releases, this option was fixed to be &quot;NO&quot;.</p> <p><b>Note</b>: &quot;DISPNAME&quot; option was introduced at release 1.012.</p> </dd> 
<dt>Replacement <b>**</b></dt> 
<dd>See &quot;Error Handling&quot; in MIME::Charset.</dd>
</dl>  <h3>Configuration Files <b>**</b></h3>
<p>Built-in defaults of option parameters for &quot;decode_mimewords&quot; (except 'Charset' option) and &quot;encode_mimewords&quot; can be overridden by configuration files: <i>MIME/Charset/Defaults.pm</i> and <i>MIME/EncWords/Defaults.pm</i>. For more details read <i>MIME/EncWords/Defaults.pm.sample</i>.</p> <h2>VERSION</h2>
<p>Consult $VERSION variable.</p>
<p>Development versions of this module may be found at &lt;http://hatuka.nezumi.nu/repos/MIME-EncWords/&gt;.</p> <h2>SEE ALSO</h2>
<p>MIME::Charset, MIME::Tools</p> <h2>AUTHORS</h2>
<p>The original version of function <b>decode_mimewords()</b> is derived from MIME::Words module that was written by: <br/> Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). <br/> David F. Skoll (dfs@roaringpenguin.com) http://www.roaringpenguin.com</p>
<p>Other stuff are rewritten or added by: <br/> Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
