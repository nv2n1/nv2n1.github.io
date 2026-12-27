---
title: "Encode::Symbol(3)"
name: "encode-symbol"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-symbol/"
description: "Encode::Symbol – Symbol Encodings"
---

<p>Encode::Symbol – Symbol Encodings</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/; 
    $symbol  = encode("symbol", $utf8); # loads Encode::Symbol implicitly
    $utf8 = decode("", $symbol);        # ditto</code></pre><h2>ABSTRACT</h2>
<p>This module implements symbol and dingbats encodings. Encodings supported are as follows.</p>

<pre>  Canonical   Alias             Description
  --------------------------------------------------------------------
  symbol
  dingbats
  AdobeZDingbat
  AdobeSymbol
  MacDingbats
</pre> <h2>DESCRIPTION</h2>
<p>To find out how to use this module in detail, see Encode.</p> <h2>SEE ALSO</h2>
<p>Encode</p>
