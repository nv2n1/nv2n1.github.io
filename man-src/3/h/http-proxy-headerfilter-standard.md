---
title: "HTTP::Proxy::HeaderFilter::standard(3)"
name: "http-proxy-headerfilter-standard"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-headerfilter-standard/"
description: "HTTP::Proxy::HeaderFilter::standard – An internal filter to respect RFC2616"
---

<p>HTTP::Proxy::HeaderFilter::standard – An internal filter to respect RFC2616</p> <h2>DESCRIPTION</h2>
<p>This is an internal filter used by HTTP::Proxy to enforce behaviour compliant with RFC 2616.</p> <h2>METHOD</h2>
<p>This filter implements a single method that is called automatically:</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>Enforce RFC 2616-compliant behaviour, by adding the &quot;Via:&quot; and &quot;X-Forwarded-For:&quot; headers (except when the proxy was instructed not to add them), decrementing the &quot;Max-Forwards:&quot; header and removing the hop-by-hop and LWP::UserAgent headers. <p>Note that the filter will automatically remove the &quot;Accept-Encoding&quot; headers if the proxy has at least one HTTP::Proxy::BodyFilter filter. (This is to ensure that the filters will receive uncompressed data.)</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::HeaderFilter, RFC 2616.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p>
<p>Thanks to Gisle Aas, for directions regarding the handling of the hop-by-hop headers.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
