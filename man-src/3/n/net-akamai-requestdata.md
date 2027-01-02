---
title: "Net::Akamai::RequestData(3)"
name: "net-akamai-requestdata"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-akamai-requestdata/"
description: "Net::Akamai::RequestData – Object to hold request data"
---

<p>Net::Akamai::RequestData – Object to hold request data</p> <h2>DESCRIPTION</h2>
<p>Data container for an akamai purge request</p> <h2>Attributes</h2> <h3>user</h3>
<p>akamai login user</p> <h3>pwd</h3>
<p>password of the akamai user</p> <h3>network</h3>
<p>akamai network (do not change)</p> <h3>ptype</h3>
<p>akamai purge type (cpcode|arl)</p> <h3>action</h3>
<p>default akamai purge action (invalidate|remove)</p> <h3>email</h3>
<p>email purge request will be sent to</p> <h3>urls</h3>
<p>array of urls to purge</p> <h3>options</h3>
<p>array of soap options</p> <h2>AUTHOR</h2>
<p>John Goulah &lt;jgoulah@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
