---
title: "Debbugs::UTF8(3)"
name: "debbugs-utf8"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-utf8/"
description: "Debbugs::UTF8 – Routines for handling conversion of charsets to UTF8"
---

<p>Debbugs::UTF8 -- Routines for handling conversion of charsets to UTF8</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::UTF8;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains routines which convert from various different charsets to UTF8.</p>  <h2>UTF-8</h2>
<p>These functions are exported with the :utf8 tag</p> <h3>encode_utf8_structure</h3>
<pre>     %newdata = encode_utf8_structure(%newdata);
</pre>
<p>Takes a complex data structure and encodes any strings with is_utf8 set into their constituent octets.</p> <h3>encode_utf8_safely</h3>
<pre>     $octets = encode_utf8_safely($string);
</pre>
<p>Given a $string, returns the octet equivalent of $string if $string is in perl's internal encoding; otherwise returns $string.</p>
<p>Silently returns REFs without encoding them. [If you want to deeply encode REFs, see encode_utf8_structure.]</p> <h3>decode_utf8_safely</h3>
<pre>     $string = decode_utf8_safely($octets);
</pre>
<p>Given $octets in UTF8, returns the perl-internal equivalent of $octets if $octets does not have is_utf8 set; otherwise returns $octets.</p>
<p>Silently returns REFs without encoding them.</p> <h3>convert_to_utf8</h3>
<pre>    $utf8 = convert_to_utf8(&quot;text&quot;,&quot;charset&quot;);
</pre>
