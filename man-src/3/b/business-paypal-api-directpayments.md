---
title: "Business::PayPal::API::DirectPayments(3)"
name: "business-paypal-api-directpayments"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-directpayments/"
description: "Business::PayPal::API::DirectPayments – PayPal DirectPayments API"
---

<p>Business::PayPal::API::DirectPayments – PayPal DirectPayments API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API qw(DirectPayments);
    ## see Business::PayPal::API documentation for parameters
    my $pp = Business::PayPal::API-&gt;new(
                        Username =&gt; 'name_api1.example.org',
                        Password =&gt; 'somepass',
                        CertFile =&gt; '/path/to/tester1.cert_key_pem.txt',
                        KeyFile  =&gt; '/path/to/tester1.cert_key_pem.txt',
                        sandbox  =&gt; 1,
                        );
    my %response = $pp-&gt;DoDirectPaymentRequest (
                        PaymentAction      =&gt; 'Sale',
                        OrderTotal         =&gt; 13.59,
                        TaxTotal           =&gt; 0.0,
                        ShippingTotal      =&gt; 0.0,
                        ItemTotal          =&gt; 0.0,
                        HandlingTotal      =&gt; 0.0,
                        InvoiceID          =&gt; 'your-tracking-number',
                        CreditCardType     =&gt; 'Visa',
                        CreditCardNumber   =&gt; '4561435600988217',
                        ExpMonth           =&gt; '01',
                        ExpYear            =&gt; '2007',
                        CVV2               =&gt; '123',
                        FirstName          =&gt; 'James',
                        LastName           =&gt; 'PuffDaddy',
                        Street1            =&gt; '1st Street LaCausa',
                        Street2            =&gt; '',
                        CityName           =&gt; 'La',
                        StateOrProvince    =&gt; 'Ca',
                        PostalCode         =&gt; '90210',
                        Country            =&gt; 'US',
                        Payer              =&gt; 'Joe@Example.org',
                        ShipToName         =&gt; 'Jane Doe',
                        ShipToStreet1      =&gt; '1234 S. Pleasant St.',
                        ShipToStreet2      =&gt; 'Suite #992',
                        ShipToCityName     =&gt; 'Vacation Town',
                        ShipToStateOrProvince =&gt; 'FL',
                        ShipToCountry      =&gt; 'US',
                        ShipToPostalCode   =&gt; '12345',
                        CurrencyID         =&gt; 'USD',
                        IPAddress          =&gt; '10.0.0.1',
                        MerchantSessionID  =&gt; '10113301',
                        );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::DirectPayments</b> implements PayPal's <b>DirectPayments</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>DoDirectPaymentRequest</h3>
<p>Implements PayPal's <b>DoDirectPaymentRequest</b> API call. Supported parameters include:</p>

<pre>        PaymentAction           ( Sale|Authorize, Sale is default )
        OrderTotal
        TaxTotal
        ShippingTotal
        ItemTotal
        HandlingTotal
        InvoiceID
        CreditCardType
        CreditCardNumber
        ExpMonth                ( two digits, leading zero )
        ExpYear                 ( four digits, 20XX )
        CVV2
        FirstName
        LastName
        Street1
        Street2
        CityName
        StateOrProvince
        PostalCode
        Country
        Payer
        ShipToName
        ShipToStreet1
        ShipToStreet2
        ShipToCityName
        ShipToStateOrProvince
        ShipToCountry
        ShipToPostalCode
        CurrencyID              (USD is default)
        IPAddress
        MerchantSessionID
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document.</p>
<p>Returns a hash containing the results of the transaction. The <b>Ack</b> element and TransactionID are the most useful return values.</p>
<p>Example:</p>

<pre>  my %resp = $pp-&gt;DoDirectPaymentRequest(
                    PaymentAction =&gt; 'Sale',
                    OrderTotal    =&gt; '10.99',
                    ...
             );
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
