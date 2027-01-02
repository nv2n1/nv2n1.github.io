---
title: "Business::PayPal::API::ExpressCheckout(3)"
name: "business-paypal-api-expresscheckout"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-expresscheckout/"
description: "Business::PayPal::API::ExpressCheckout – PayPal Express Checkout API"
---

<p>Business::PayPal::API::ExpressCheckout – PayPal Express Checkout API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::PayPal::API::ExpressCheckout;
  ## see Business::PayPal::API documentation for parameters
  my $pp = Business::PayPal::API::ExpressCheckout-&gt;new( ... );
  my %resp = $pp-&gt;SetExpressCheckout
               ( OrderTotal =&gt; '55.43',   ## defaults to USD
                 ReturnURL  =&gt; 'http://site.tld/return.html',
                 CancelURL  =&gt; 'http://site.tld/cancellation.html', );
  ... time passes, buyer validates the token with PayPal ...
  my %details = $pp-&gt;GetExpressCheckoutDetails($resp{Token});
  ## now ask PayPal to xfer the money
  my %payinfo = $pp-&gt;DoExpressCheckoutPayment( Token =&gt; $details{Token},
                                               PaymentAction =&gt; 'Sale',
                                               PayerID =&gt; $details{PayerID},
                                               OrderTotal =&gt; '55.43' );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::ExpressCheckout</b> implements PayPal's <b>Express Checkout API</b> using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>SetExpressCheckout</h3>
<p>Implements PayPal's &quot;Website Payment Pro&quot; <b>SetExpressCheckout</b> API call. Supported parameters include:</p>

<pre>  Token
  OrderTotal
  currencyID
  MaxAmount
  OrderDescription
  Custom
  InvoiceID
  ReturnURL
  CancelURL
  Address
  ReqConfirmShipping
  NoShipping
  AddressOverride
  LocaleCode
  PageStyle
  'cpp-header-image'
  'cpp-header-border-color'
  'cpp-header-back-color'
  'cpp-payflow-color'
  PaymentAction
  BuyerEmail
  BillingType
  BillingAgreementDescription
  PaymentType
  BillingAgreementCustom
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document. The default currency setting is 'USD' if not otherwise specified.</p>
<p>Returns a hash containing a 'Token' key, whose value represents the PayPal transaction token.</p>
<p>Required fields:</p>

<pre>  OrderTotal, ReturnURL, CancelURL.
    my %resp = $pp-&gt;SetExpressCheckout();
    my $token = $resp{Token};
</pre>
<p>Example (courtesy Ollie Ready):</p>

<pre>  my $address = {
        Name            =&gt;      'Some Customer',
        Street1         =&gt;      '888 Test St.',
        Street2         =&gt;      'Suite 9',
        CityName        =&gt;      'San Diego',
        StateOrProvince =&gt;      'CA',
        PostalCode      =&gt;      '92111',
        Country         =&gt;      'US',
        Phone           =&gt;      '123-123-1234',
  };
  my %response = $pp-&gt;SetExpressCheckout(
        OrderTotal      =&gt;      '11.01',
        ReturnURL       =&gt;      '&lt;![CDATA[http://example.com/p?cmd=checkout]]&gt;',
        CancelURL       =&gt;      'http://example.com',
        PaymentAction   =&gt;      'Authorization',
        AddressOverride =&gt;      1,
        Address         =&gt;      $address,
  );
</pre> <h3>GetExpressCheckoutDetails</h3>
<p>Implements PayPal's WPP <b>SetExpressCheckout</b> API call. Supported parameters include:</p>

<pre>  Token
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document. This is the same token you received from <b>SetExpressCheckout</b>.</p>
<p>Returns a hash with the following keys:</p>

<pre>  Token
  Custom
  InvoiceID
  ContactPhone
  Payer
  PayerID
  PayerStatus
  FirstName
  LastName
  PayerBusiness
  AddressStatus
  Name
  Street1
  Street2
  CityName
  StateOrProvince
  PostalCode
  Country
</pre>
<p>Required fields:</p>

<pre>  Token
</pre> <h3>DoExpressCheckoutPayment</h3>
<p>Implements PayPal's WPP <b>SetExpressCheckout</b> API call. Supported parameters include:</p>

<pre>  Token
  PaymentAction (defaults to 'Sale' if not supplied)
  PayerID
  currencyID (defaults to 'USD' if not supplied)
  OrderTotal
  OrderDescription
  ItemTotal
  ShippingTotal
  HandlingTotal
  TaxTotal
  Custom
  InvoiceID
  ButtonSource
  NotifyURL
  ST_Name
  ST_Street1
  ST_Street2
  ST_CityName
  ST_StateOrProvince
  ST_Country
  ST_PostalCode
  PDI_Name
  PDI_Amount
  PDI_Number
  PDI_Quantity
  PDI_Tax
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document.</p>
<p>Returns a hash with the following keys:</p>

<pre>  Token
  TransactionID
  TransactionType
  PaymentType
  PaymentDate
  GrossAmount
  FeeAmount
  SettleAmount
  TaxAmount
  ExchangeRate
  PaymentStatus
  PendingReason
  BillingAgreementID (if BillingType 'MerchantInitiatedBilling'
                      was specified during SetExpressCheckout)
</pre>
<p>Required fields:</p>

<pre>  Token, PayerID, OrderTotal
</pre> <h3>ERROR HANDLING</h3>
<p>See the <b>ERROR HANDLING</b> section of <b>Business::PayPal::API</b> for information on handling errors.</p> <h2>EXAMPLES</h2>
<p>Andy Spiegl &lt;paypalcheckout.Spiegl@kascada.com&gt; has kindly donated some example code (in German) which may be found in the <i>eg</i> directory of this archive. Additional code examples may be found in the <i>t</i> test directory.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>SOAP::Lite, Business::PayPal::API, &lt;https://www.paypal.com/IntegrationCenter/ic_expresscheckout.html&gt;, &lt;https://developer.paypal.com/en_US/pdf/PP_APIReference.pdf&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
