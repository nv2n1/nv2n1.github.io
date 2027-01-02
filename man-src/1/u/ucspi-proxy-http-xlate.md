---
title: "ucspi-proxy-http-xlate(1)"
name: "ucspi-proxy-http-xlate"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucspi-proxy-http-xlate/"
description: "ucspi-proxy-http-xlate – Translating HTTP proxy"
---

<p>ucspi-proxy-http-xlate – Translating HTTP proxy</p> <h2>SYNOPSIS</h2>
<pre><code>ucspi-proxy-http-xlate [ -v ] search replace [ search replace [...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>ucspi-proxy-http-xlate</b> is a HTTP proxy for a UCSPI client/server pair that can translate strings within HTTP content on the fly. All occurrences of <i>search</i> are replaced with <i>replace</i>. If the HTTP response from the server contained a <b>Content-Length</b> header, it is replaced with the length of the translated content.</p> <h2>SEE ALSO</h2>
<p>ucspi-proxy(1)</p> <h2>CAVEATS</h2>
<p>All content is translated. This could cause some odd side-effects if a search string is found in a binary response, such as an image.</p>
