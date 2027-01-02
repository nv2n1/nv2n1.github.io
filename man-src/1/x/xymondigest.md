---
title: "xymondigest(1)"
name: "xymondigest"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xymondigest/"
description: "xymondigest – calculate message digests"
---

<p>xymondigest – calculate message digests</p> <h2>SYNOPSIS</h2>
<pre><code>xymondigest md5|sha1|sha256|sha512|sha224|sha384|rmd160 [filename]</code></pre><h2>DESCRIPTION</h2>
<p><i>xymondigest(1)</i> is a utility to calculate message digests for a file or document. It is used when defining HTTP- or FTP-based content checks, where <i>xymonnet(1)</i> checks that a URL returns a specific document; instead of having to compare the entire document, the comparison is done against a pre-computed message digest value using the MD5, RIPEMD160, SHA1 or any of the SHA2 (SHA-512, SHA-256, SHA-384, SHA-224) message digest algorithms.</p>
<p>The optional <b>filename</b> parameter is the input file whose message digest should be calculated; if no filename is given, the data is read from standard input.</p>
<p>xymondigest outputs a string containing the digest algorithm and the computed message digest. This is in a format suitable for use in the <i>hosts.cfg(5)</i> definition of a content check.</p>
 <h2>EXAMPLE</h2><p> $ xymondigest md5 index.html <br/> md5:88b81b110a85c83db56a939caa2e2cf6</p>
<p> <br/> $ curl -s http://www.foo.com/ | xymondigest sha1 <br/> sha1:e5c69784cb971680e2c7380138e04021a20a45a2</p>
 <h2>SEE ALSO</h2>
<p>xymonnet(1), hosts.cfg(5)</p>
