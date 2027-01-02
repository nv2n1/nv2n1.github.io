---
title: "Business::PayPal::API::VoidRequest(3)"
name: "business-paypal-api-voidrequest"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-voidrequest/"
description: "Business::PayPal::API::VoidRequest – PayPal VoidRequest API"
---

<p>Business::PayPal::API::VoidRequest – PayPal VoidRequest API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API::VoidRequest;
    # see Business::PayPal::API documentation for parameters
    my $pp = Business::PayPal::API::VoidRequest-&gt;new( ... );
    my %response = $pp-&gt;DoVoidRequest(
        AuthorizationID =&gt; $transid Note =&gt; "Please come again!" );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::VoidRequest</b> implements PayPal's <b>VoidRequest</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>DoVoidRequest</h3>
<p>Implements PayPal's <b>DoVoidRequest</b> API call. Supported parameters include:</p>

<pre>  AuthorizationID
  Note
</pre>
<p>The <b>AuthorizationID</b> is the original ID. Not a subsequent ID from a <b>ReAuthorizationRequest</b>. The note is a 255 character message for whatever purpose you deem fit.</p>
<p>Returns a hash containing the results of the transaction. The <b>Ack</b> element is likely the only useful return value at the time of this revision (the Nov. 2005 errata to the Web Services API indicates that the documented fields 'AuthorizationID', 'GrossAmount', etc. are <i>not</i> returned with this API call).</p>
<p>Example:</p>

<pre>  my %resp = $pp-&gt;DoVoidRequest( AuthorizationID =&gt; $trans_id,
                                 Note            =&gt; 'Sorry about that.' );
  unless( $resp{Ack} !~ /Success/ ) {
      for my $error ( @{$response{Errors}} ) {
          warn &quot;Error: &quot; . $error-&gt;{LongMessage} . &quot;\n&quot;;
      }
  }
</pre> <h3>ERROR HANDLING</h3>
<p>See the <b>ERROR HANDLING</b> section of <b>Business::PayPal::API</b> for information on handling errors.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>&lt;https://developer.paypal.com/en_US/pdf/PP_APIReference.pdf&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
