---
title: "Sisimai::RFC2045(3)"
name: "sisimai-rfc2045"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-rfc2045/"
description: "Sisimai::RFC2045 – MIME Utilities"
---

<p>Sisimai::RFC2045 – MIME Utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::RFC2045;
    my $e = '=?utf-8?B?55m954yr44Gr44KD44KT44GT?=';
    my $v = Sisimai::RFC2045-&gt;is_encoded(\$e);
    print $v;   # 1
    my $x = Sisimai::RFC2045-&gt;decodeH([$e]);
    print $x;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::RFC2045&quot; is MIME Utilities for Sisimai, is formerly known as &quot;Sisimai::MIME&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>is_encoded(Scalar Reference)</b>&quot;</h3>
<p>is_encoded() method returns that the argument is a MIME-Encoded string or not.</p>

<pre>    my $e = '=?utf-8?B?55m954yr44Gr44KD44KT44GT?=';
    my $v = Sisimai::RFC2045-&gt;is_encoded(\$e);  # 1
</pre> <h3>&quot;<b>decodeH(Array-Ref)</b>&quot;</h3>
<p>decodeH() method is a decoding method for getting the original string from the MIME-Encoded string in the email headers.</p>

<pre>    my $r = '=?utf-8?B?55m954yr44Gr44KD44KT44GT?=';
    my $v = Sisimai::RFC2045-&gt;decodeH([$r]);
</pre> <h3>&quot;<b>decodeB(\String)</b>&quot;</h3>
<p>&quot;decodeB&quot; method is a decoding method for getting the original string from the MIME Base64 encoded string.</p>

<pre>    my $r = '44Gr44KD44O844KT';
    my $v = Sisimai::RFC2045-&gt;decodeB(\$r);
</pre> <h3>&quot;<b>decodeQ(\String)</b>&quot;</h3>
<p>&quot;decodeQ&quot; method is a decoding method for getting the original string from the MIME quoted-printable encoded string.</p>

<pre>    my $r = '=4e=65=6b=6f';
    my $v = Sisimai::RFC2045-&gt;decodeQ(\$r);
</pre> <h3>&quot;<b>parameter(String, String)</b>&quot;</h3>
<p>parameter() method returns the value of parameter in &quot;Content-Type:&quot; header.</p>

<pre>    my $r = 'Content-Type: multipart/mixed; boundary=Apple-Mail-1-526612466'; charset=utf8;
    print Sisimai::RFC2045-&gt;parameter($r, 'charset');  # utf8
    print Sisimai::RFC2045-&gt;parameter($r, 'boundary'); # Apple-Mail-1-526612466
    print Sisimai::RFC2045-&gt;parameter($r);             # multipart/mixed
</pre> <h3>&quot;<b>boundary(String, Integer)</b>&quot;</h3>
<p>boundary() method returns the boundary string from the value of &quot;Content-Type:&quot; header.</p>

<pre>    my $r = 'Content-Type: multipart/mixed; boundary=Apple-Mail-1-526612466';
    my $v = Sisimai::RFC2045-&gt;boundary($r);
    print $v;   # Apple-Mail-1-526612466
    print Sisimai::RFC2045-&gt;boundary($r, 0); # --Apple-Mail-1-526612466
    print Sisimai::RFC2045-&gt;boundary($r, 1); # --Apple-Mail-1-526612466--
</pre> <h3>&quot;<b>haircut(\String, Boolean)</b>&quot;</h3>
<p>haircut() method remove unused headers from the &quot;multipart/* &quot;block.</p> <h3>&quot;<b>levelout(String, \String)</b>&quot;</h3>
<p>&quot;levelout&quot; method breaks the &quot;multipart/*&quot; message block into each part and returns an array reference.</p> <h3>&quot;<b>makeflat(String, \String)</b>&quot;</h3>
<p>&quot;makeflat&quot; method makes flat &quot;multipart/*&quot; message: This method breaks &quot;multipart/*&quot; block into each part, remove parts which are not needed to decode the bounce message such as &quot;image/*&quot; MIME type, and decode the encoded text part (&quot;text/*&quot;, &quot;message/*&quot;) in the body of each part that has &quot;Content-Transfer-Encoding:&quot; header and the value of the header is quoted-printabe, base64, or 7bit.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2016,2018-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
