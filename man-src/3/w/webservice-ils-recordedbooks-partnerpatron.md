---
title: "WebService::ILS::RecordedBooks::PartnerPatron(3)"
name: "webservice-ils-recordedbooks-partnerpatron"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-ils-recordedbooks-partnerpatron/"
description: "WebService::ILS::RecordedBooks::PartnerPatron – RecordedBooks patner API for an individual patron"
---

<p>WebService::ILS::RecordedBooks::PartnerPatron – RecordedBooks patner API for an individual patron</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::ILS::RecordedBooks::PartnerPatron;</code></pre><h2>DESCRIPTION</h2>
<p>WebService::ILS::RecordedBooks::PartnerPatron - services that use trusted partner credentials to operat on behalf of a specified patron</p>
<p>See WebService::ILS::RecordedBooks::Partner</p> <h2>CONSTRUCTOR</h2> <h3>new (%params_hash or $params_hashref)</h3>
<p><i>Additional constructor params:</i></p>
<dl> 
<dt>&quot;user_id&quot; =&gt; RecordedBooks user id (barcode), or email</dt> 

</dl>
<p>&quot;client_id&quot; is either RecordedBooks id (barcode) or email</p> <h2>NATIVE METHODS</h2> <h3>native_patron ()</h3>
<p>This method cannot be called</p> <h2>LICENSE</h2>
<p>Copyright (C) Catalyst IT NZ Ltd Copyright (C) Bywater Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Srdjan JankoviX &lt;srdjan@catalyst.net.nz&gt;</p>
