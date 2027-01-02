---
title: "Business::PayPal::API::RecurringPayments(3)"
name: "business-paypal-api-recurringpayments"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-recurringpayments/"
description: "Business::PayPal::API::RecurringPayments – PayPal RecurringPayments API"
---

<p>Business::PayPal::API::RecurringPayments – PayPal RecurringPayments API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API::RecurringPayments;
    my $pp = Business::PayPal::API::RecurringPayments-&gt;new( ... );
    my %resp = $pp-&gt;FIXME
    # Ask PayPal to charge a new transaction from the ReferenceID
    # This method is used both for Recurring Transactions as well
    # as for Express Checkout's MerchantInitiatedBilling, where
    # ReferenceID is the BillingAgreementID returned from
    # ExpressCheckout-&gt;DoExpressCheckoutPayment
    my %payinfo = $pp-&gt;DoReferenceTransaction(
        ReferenceID   =&gt; $details{ReferenceID},
        PaymentAction =&gt; 'Sale',
        OrderTotal    =&gt; '55.43'
    );</code></pre><h2>DESCRIPTION</h2>
<p>THIS MODULE IS NOT COMPLETE YET. PLEASE DO NOT REPORT ANY BUGS RELATED TO IT.</p> <h3>DoReferenceTransaction</h3>
<p>Implements PayPal's WPP <b>DoReferenceTransaction</b> API call. Supported parameters include:</p>

<pre>  ReferenceID (aka BillingAgreementID)
  PaymentAction (defaults to 'Sale' if not supplied)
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
  ST_Phone
  PDI_Name
  PDI_Description
  PDI_Amount
  PDI_Number
  PDI_Quantity
  PDI_Tax
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document.</p>
<p>Returns a hash with the following keys:</p>

<pre>  BillingAgreementID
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
  ReasonCode
</pre>
<p>Required fields:</p>

<pre>  ReferenceID, OrderTotal
</pre> <h2>SEE ALSO</h2>
<p>&lt;https://developer.paypal.com/en_US/pdf/PP_APIReference.pdf&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
