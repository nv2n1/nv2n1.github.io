---
title: "Business::OnlinePayment::AuthorizeNet::AIM::ErrorCodes(3)"
name: "business-onlinepayment-authorizenet-aim-errorcodes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-onlinepayment-authorizenet-aim-errorcodes/"
description: "Business::OnlinePayment::AuthorizeNet::AIM::ErrorCodes – Easy lookup of Authorize.Net's AIM result reason codes"
---

<p>Business::OnlinePayment::AuthorizeNet::AIM::ErrorCodes – Easy lookup of Authorize.Net's AIM result reason codes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::OnlinePayment::AuthorizeNet::AIM::ErrorCodes 'lookup';
    my $result = lookup( $result_code );
    # $result = { reason =&gt; ..., notes =&gt; ... };</code></pre><p>or</p><pre><code>    use Business::OnlinePayment::AuthorizeNet::AIM::ErrorCodes '%ERRORS';
    my $result = $ERRORS{ $result_code };</code></pre><h2>DESCRIPTION</h2>
<p>This module exists to lookup the textual descriptions of errors returned by Authorize.Net's AIM submission method. The error messages returned in the gateway's response are often not as useful as those in Authorize.Net's AIM guide (&lt;http://www.authorize.net/support/AIM_guide.pdf&gt;).</p> <h3>lookup CODE</h3>
<p>Takes the result code returned by Authorize.Net's AIM gateway. Returns a hashref containing two keys, &quot;reason&quot; and &quot;notes&quot; (which may be empty) if the lookup is successful, undef otherwise.</p> <h2>AUTHOR</h2>
<p>Thomas Sibley &lt;trs@bestpractical.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2008.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
