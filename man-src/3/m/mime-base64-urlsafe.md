---
title: "MIME::Base64::URLSafe(3)"
name: "mime-base64-urlsafe"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-base64-urlsafe/"
description: "MIME::Base64::URLSafe – Perl version of Python's URL-safe base64 codec"
---

<p>MIME::Base64::URLSafe – Perl version of Python's URL-safe base64 codec</p> <h2>SYNOPSIS</h2>
<pre><code>  use MIME::Base64::URLSafe;
  
  $encoded = urlsafe_b64encode('Alladdin: open sesame');
  $decoded = urlsafe_b64decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module is a perl version of python's URL-safe base64 encoder / decoder.</p>
<p>When embedding binary data in URL, it is preferable to use base64 encoding. However, two characters ('+' and '/') used in the standard base64 encoding have special meanings in URLs, often leading to re-encoding with URL-encoding, or worse, interoperability problems.</p>
<p>To overcome the problem, the module provides a variation of base64 codec compatible with python's urlsafe_b64encode / urlsafe_b64decode.</p>
<p>Modification rules from base64:</p>

<pre>    use '-' and '_' instead of '+' and '/'
    no line feeds
    no trailing equals (=)
</pre>
<p>The following functions are provided:</p>

<pre>    urlsafe_b64encode($str)
    urlsafe_b64decode($str)
</pre>
<p>If you prefer not to import these routines to your namespace, you can call them as:</p>

<pre>    use MIME::Base64::URLSafe ();
    $encoded = MIME::Base64::URLSafe::encode($decoded);
    $decoded = MIME::Base64::URLSafe::decode($encoded);
</pre> <h2>SEE ALSO</h2>
<p>MIME::Base64</p>
<p>Fore more discussion on using base64 encoding in URL applications, see: http://en.wikipedia.org/wiki/Base64#URL_Applications</p> <h2>AUTHOR</h2>
<p>Kazuho Oku &lt;kazuho ___at___ labs.cybozu.co.jp&gt;</p>
<p>Copyright (C) 2006 Cybozu Labs, Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
