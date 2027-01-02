---
title: "Net::OpenID::URIFetch(3)"
name: "net-openid-urifetch"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-urifetch/"
description: "Net::OpenID::URIFetch – fetch and cache content from HTTP URLs"
---

<p>Net::OpenID::URIFetch – fetch and cache content from HTTP URLs</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>DESCRIPTION</h2>
<p>This is roughly based on Ben Trott's URI::Fetch module, but URI::Fetch doesn't cache enough headers that Yadis can be implemented with it, so this is a lame copy altered to allow Yadis support.</p>
<p>Hopefully one day URI::Fetch can be modified to do what we need and this can go away.</p>
<p>This module is tailored to the needs of Net::OpenID::Consumer and probably isn't much use outside of it. See URI::Fetch for a more general module.</p>
