---
title: "Encode::EBCDIC(3)"
name: "encode-ebcdic"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-ebcdic/"
description: "Encode::EBCDIC – EBCDIC Encodings"
---

<p>Encode::EBCDIC – EBCDIC Encodings</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/; 
    $posix_bc  = encode("posix-bc", $utf8); # loads Encode::EBCDIC implicitly
    $utf8 = decode("", $posix_bc);          # ditto</code></pre><h2>ABSTRACT</h2>
<p>This module implements various EBCDIC-Based encodings. Encodings supported are as follows.</p>

<pre>  Canonical   Alias             Description
  --------------------------------------------------------------------
  cp37  
  cp500  
  cp875  
  cp1026  
  cp1047  
  posix-bc
</pre> <h2>DESCRIPTION</h2>
<p>To find how to use this module in detail, see Encode.</p> <h2>SEE ALSO</h2>
<p>Encode, perlebcdic</p>
