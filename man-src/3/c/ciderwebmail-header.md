---
title: "CiderWebmail::Header(3)"
name: "ciderwebmail-header"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-header/"
description: "CiderWebmail::Header"
---

<h3>transform({ type =&gt; $header_name, data =&gt; $header_data })</h3>
<p>'transform' a header from the 'raw' state (the way it was returned from the server) to an appropriate object. if no appropriate object exists the header will be decoded (using <b>decode_mime_words()</b>) and UTF-8 encoded</p>
<p>the following 'transformations' take place:</p>
<ul> <li>from -&gt; Email::Address::XS object</li> <li>to -&gt; Email::Address::XS object</li> <li>cc -&gt; Email::Address::XS object</li> <li>date -&gt; CiderWebmail::Date object</li>
</ul>
