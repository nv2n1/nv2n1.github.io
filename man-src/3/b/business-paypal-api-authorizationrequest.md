---
title: "Business::PayPal::API::AuthorizationRequest(3)"
name: "business-paypal-api-authorizationrequest"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-authorizationrequest/"
description: "Business::PayPal::API::AuthorizationRequest – PayPal AuthorizationRequest API"
---

<p>Business::PayPal::API::AuthorizationRequest – PayPal AuthorizationRequest API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::PayPal::API::AuthorizationRequest;
  ## see Business::PayPal::API documentation for parameters
  my $pp = new Business::PayPal::API::DoAuthorizationRequest ( ... );
  my %response = $pp-&gt;DoAuthorizationRequest (
                                         TransactionID =&gt; $transid,
                                         CurrencyID    =&gt; $currencyID,
                                         Amount         =&gt; $amout,
                                         );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::AuthorizationRequest</b> implements PayPal's <b>AuthorizationRequest</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox. This request is only used with &quot;Order&quot; type Authorizations. An &quot;Order&quot; must first be placed using the ExpressCheckout module. DirectPayment authorizations can only be used for &quot;Basic&quot; authorizations.</p> <h3>AuthorizationRequest</h3>
<p>Implements PayPal's <b>AuthorizationRequest</b> API call. Supported parameters include:</p>

<pre>  TransactionID
  Amount
  currencyID (defaults to 'USD' if not supplied)
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document. The default <b>currencyID</b> setting is 'USD' if not otherwise specified.</p>
<p>Returns a hash containing the results of the transaction.</p>
<p>Example:</p>

<pre>  my %resp = $pp-&gt;DoAuthorizationRequest (
                                          TransactionID =&gt; $trans_id,
                                          Amount        =&gt; '15.00',
                                          );
  unless( $resp{Ack} ne 'Success' ) {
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
