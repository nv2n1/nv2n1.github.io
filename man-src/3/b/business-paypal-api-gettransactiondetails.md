---
title: "Business::PayPal::API::GetTransactionDetails(3)"
name: "business-paypal-api-gettransactiondetails"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-gettransactiondetails/"
description: "Business::PayPal::API::GetTransactionDetails – PayPal GetTransactionDetails API"
---

<p>Business::PayPal::API::GetTransactionDetails – PayPal GetTransactionDetails API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API::GetTransactionDetails;
    my $pp = Business::PayPal::API::GetTransactionDetails-&gt;new( ... );</code></pre><p>or</p><pre><code>    # see Business::PayPal::API documentation for parameters
    use Business::PayPal::API qw(GetTransactionDetails);
    my $pp = Business::PayPal::API-&gt;new( ... );
    my %response = $pp-&gt;GetTransactionDetails( TransactionID =&gt; $transid, );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::GetTransactionDetails</b> implements PayPal's <b>GetTransactionDetails</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>GetTransactionDetails</h3>
<p>Implements PayPal's <b>GetTransactionDetails</b> API call. Supported parameters include:</p>

<pre>  TransactionID
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document.</p>
<p>Returns a hash containing the transaction details, including these fields:</p>

<pre>  Business
  Receiver
  ReceiverID
  Payer
  PayerID
  PayerStatus
  Salutation
  FirstName
  MiddleName
  LastName
  PayerCountry
  PayerBusiness
  AddressOwner
  AddressStatus
  ADD_Name
  Street1
  Street2
  CityName
  StateOrProvince
  Country
  CountryName
  Phone
  PostalCode
  TransactionID
  ParentTransactionID
  ReceiptID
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
  InvoiceID
  Custom
  Memo
  SalesTax
  PII_SaleTax
  PII_Name
  PII_Number
  PII_Quantity
  PII_Amount
  PII_Options
  PII_SubscriptionID
  PII_SubscriptionDate
  PII_EffectiveDate
  PII_RetryTime
  PII_Username
  PII_Password
  PII_Recurrences
  PII_reattempt
  PII_recurring
  PII_Amount
  PII_period
  PII_BuyerID
  PII_ClosingDate
  PII_multiItem
</pre>
<p>As described in the API document. Note: some fields have prefixes to remove ambiguity for like-named fields (e.g., &quot;PII_&quot;).</p>
<p>If there are multiple PaymentItems, then an additional field 'PaymentItems' will be available with an arrayref of PaymentItem records:</p>

<pre>  PaymentItems =&gt; [ { SalesTax =&gt; ...,
                      Name     =&gt; '...',
                      Number   =&gt; '...',
                      Quantity =&gt; '...',
                      Amount   =&gt; '...',
                      Options  =&gt; { 'key0' =&gt; 'value0',
                                    'key1' =&gt; 'value1' },
                    },
                    { SalesTax =&gt; ..., etc.
                    } ]
</pre>
<p>Example:</p>

<pre>  my %resp = $pp-&gt;GetTransactionDetails( TransactionID =&gt; $trans_id );
  print &quot;Payer: $resp{Payer}\n&quot;;
  for my $item ( @{ $resp{PaymentItems} } ) {
      print &quot;Name: &quot; . $item-&gt;{Name} . &quot;\n&quot;;
      print &quot;Amt: &quot; . $item-&gt;{Amount} . &quot;\n&quot;;
      for my $optionname (keys %$item-&gt;{Options}) {
          print &quot;Option: $optionname is &quot; . $item-&gt;{Options}{$optionname} . &quot;\n&quot;;
      }
  }
</pre> <h3>PaymentItem Options Limitations</h3>
<p>Note, BTW, that PayPal has a limitation such that each PaymentItem can contain only two Options. See: <br/> &lt;https://www.paypal.com/cgi-bin/webscr?cmd=p/xcl/rec/options-help-outside&gt; <br/> &lt;https://developer.paypal.com/webapps/developer/docs/classic/paypal-payments-standard/integration-guide/Appx_websitestandard_htmlvariables/&gt;</p>
<p>This hack may be of interest if you want to sneak in four options: <br/> &lt;https://ppmts.custhelp.com/app/answers/detail/a_id/298/kw/soap%20gettransactiondetails%20option&gt;</p> <h3>ERROR HANDLING</h3>
<p>See the <b>ERROR HANDLING</b> section of <b>Business::PayPal::API</b> for information on handling errors.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>&lt;https://developer.paypal.com/en_US/pdf/PP_APIReference.pdf&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
