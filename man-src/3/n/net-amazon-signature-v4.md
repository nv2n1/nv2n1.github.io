---
title: "Net::Amazon::Signature::V4(3)"
name: "net-amazon-signature-v4"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-signature-v4/"
description: "Net::Amazon::Signature::V4 – Implements the Amazon Web Services signature version 4, AWS4-HMAC-SHA256"
---

<p>Net::Amazon::Signature::V4 – Implements the Amazon Web Services signature version 4, AWS4-HMAC-SHA256</p> <h2>VERSION</h2>
<p>Version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Amazon::Signature::V4;
    my $sig = Net::Amazon::Signature::V4-&gt;new( $access_key_id, $secret, $endpoint, $service );
    my $req = HTTP::Request-&gt;parse( $request_string );
    my $signed_req = $sig-&gt;sign( $req );
    ...</code></pre><h2>DESCRIPTION</h2>
<p>This module signs an HTTP::Request to Amazon Web Services by appending an Authorization header. Amazon Web Services signature version 4, AWS4-HMAC-SHA256, is used.</p>
<p>The primary purpose of this module is to be used by Net::Amazon::Glacier.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $sig = Net::Amazon::Signature::V4-&gt;new( $access_key_id, $secret, $endpoint, $service );
    my $sig = Net::Amazon::Signature::V4-&gt;new({
        access_key_id =&gt; $access_key_id,
        secret        =&gt; $secret,
        endpoint      =&gt; $endpoint,
        service       =&gt; $service,
    });
</pre>
<p>Constructs the signature object, which is used to sign requests.</p>
<p>Note that the access key ID is an alphanumeric string, not your account ID. The endpoint could be &quot;eu-west-1&quot;, and the service could be &quot;glacier&quot;.</p>
<p>Since version 0.20, parameters can be passed in a hashref. The keys &quot;access_key_id&quot;, &quot;secret&quot;, &quot;endpoint&quot;, and &quot;service&quot; are required. &quot;security_token&quot;, if passed, will be applied to each signed request as the &quot;X-Amz-Security-Token&quot; header.</p> <h3>sign</h3>
<pre>    my $signed_request = $sig-&gt;sign( $request );
</pre>
<p>Signs a request with your credentials by appending the Authorization header. $request should be an HTTP::Request. The signed request is returned.</p> <h2>AUTHOR</h2>
<p>Tim Nordenfur, &quot;&lt;tim at gurka.se&gt;&quot;</p>
<p>Maintained by Dan Book, &quot;&lt;dbook at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-Net-Amazon-Signature-V4 at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Net-Amazon-Signature-V4&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Net::Amazon::Signature::V4
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Net-Amazon-Signature-V4&gt;</p> </li> <li>Source on GitHub <p>&lt;https://github.com/Grinnz/Net-Amazon-Signature-V4&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/release/Net-Amazon-Signature-V4&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2012 by Tim Nordenfur.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
