---
title: "Jifty::DBI::Filter::base64(3)"
name: "jifty-dbi-filter-base64"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-base64/"
description: "Jifty::DBI::Filter::base64 – Encodes data as base64"
---

<p>Jifty::DBI::Filter::base64 – Encodes data as base64</p> <h2>DESCRIPTION</h2>
<p>This filter allow you to store arbitrary data in a column of type 'text'.</p> <h3>encode</h3>
<p>If value is defined, then encodes it using &quot;encode_base64&quot; in MIME::Base64 after passing it through &quot;encode_utf8&quot; in Encode. Does nothing if value is not defined.</p> <h3>decode</h3>
<p>If value is defined, then decodes it using &quot;decode_base64&quot; in MIME::Base64, otherwise do nothing.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, MIME::Base64</p>
