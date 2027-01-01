---
title: "Mail::SpamAssassin::Pyzor::Digest::Pieces(3)"
name: "mail-spamassassin-pyzor-digest-pieces"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-pyzor-digest-pieces/"
description: "Mail::SpamAssassin::Pyzor::Digest::Pieces – Pyzor backend logic module"
---

<p>Mail::SpamAssassin::Pyzor::Digest::Pieces – Pyzor backend logic module</p> <h2>DESCRIPTION</h2>
<p>This module houses backend logic for Mail::SpamAssassin::Pyzor::Digest.</p>
<p>It reimplements logic found in pyzor's <i>digest.py</i> module (&lt;https://github.com/SpamExperts/pyzor/blob/master/pyzor/digest.py&gt;).</p> <h2>FUNCTIONS</h2> <h3>$strings_ar = digest_payloads( $EMAIL_MIME )</h3>
<p>This imitates the corresponding object method in <i>digest.py</i>. It returns a reference to an array of strings. Each string can be either a byte string or a character string (e.g., UTF-8 decoded).</p>
<p>NB: RFC 2822 stipulates that message bodies should use CRLF line breaks, not plain LF (nor plain CR). We will thus convert any plain CRs in a quoted-printable message body into CRLF. Python, though, doesn't do this, so the output of our implementation of digest_payloads() diverges from that of the Python original. It doesn't ultimately make a difference since the line-ending whitespace gets trimmed regardless, but it's necessary to factor in when comparing the output of our implementation with the Python output.</p> <h3>normalize( $STRING )</h3>
<p>This imitates the corresponding object method in <i>digest.py</i>. It modifies $STRING in-place.</p>
<p>As with the original implementation, if $STRING contains (decoded) Unicode characters, those characters will be parsed accordingly. So:</p>

<pre>    $str = &quot;123\xc2\xa0&quot;;   # [ c2 a0 ] == \u00a0, non-breaking space
    normalize($str);
</pre>
<p>The above will leave $str alone, but this:</p>

<pre>    utf8::decode($str);
    normalize($str);
</pre>
<p>... will trim off the last two bytes from $str.</p> <h3>$yn = should_handle_line( $STRING )</h3>
<p>This imitates the corresponding object method in <i>digest.py</i>. It returns a boolean.</p> <h3>$sr = assemble_lines( \@LINES )</h3>
<p>This assembles a string buffer out of @LINES. The string is the buffer of octets that will be hashed to produce the message digest.</p>
<p>Each member of @LINES is expected to be an <b>octet string</b>, not a character string.</p> <h3>($main, $sub, $encoding, $checkval) = parse_content_type( $CONTENT_TYPE )</h3> <h3>@lines = splitlines( $TEXT )</h3>
<p>Imitates &quot;str.splitlines()&quot;. (cf. &quot;pydoc str&quot;)</p>
<p>Returns a plain list in list context. Returns the number of items to be returned in scalar context.</p>
