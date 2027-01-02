---
title: "Business::PayPal::API::TransactionSearch(3)"
name: "business-paypal-api-transactionsearch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-transactionsearch/"
description: "Business::PayPal::API::TransactionSearch – PayPal TransactionSearch API"
---

<p>Business::PayPal::API::TransactionSearch – PayPal TransactionSearch API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API::TransactionSearch;
    # see Business::PayPal::API documentation for parameters
    my $pp = Business::PayPal::API::TransactionSearch-&gt;new( ... );
    my $transactions = $pp-&gt;TransactionSearch(
        StartDate     =&gt; '1998-01-01T00:00:00Z',
        TransactionID =&gt; $transid,
    );
    my $received = $pp-&gt;TransactionSearch(
        StartDate        =&gt; '2015-11-13T00:00:00Z',
        EndDate          =&gt; '2015-11-13T00:00:00Z',
        Status           =&gt; 'Success',
        TransactionClass =&gt; 'Received',
    );</code></pre><h2>DESCRIPTION</h2>
<p>Business::PayPal::API::TransactionSearch implements PayPal's <b>TransactionSearch</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>TransactionSearch</h3>
<p>Implements PayPal's <b>TransactionSearch</b> API call. Supported parameters include:</p>

<pre>  StartDate (required)
  EndDate
  Payer
  Receiver
  TransactionID
  PayerName
  AuctionItemNumber
  InvoiceID
  TransactionClass
  Amount
  CurrencyCode
  Status
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document. The syntax for StartDate is:</p>

<pre>  YYYY-MM-DDTHH:MM:SSZ
</pre>
<p>'T' and 'Z' are literal characters 'T' and 'Z' respectively, e.g.:</p>

<pre>  2005-12-22T08:51:28Z
</pre>
<p>Returns a list reference containing up to 100 matching records (as per the PayPal Web Services API). Each record is a hash reference with the following fields:</p>

<pre>  Timestamp
  Timezone
  Type
  Payer
  PayerDisplayName
  TransactionID
  Status
  GrossAmount
  FeeAmount
  NetAmount
</pre>
<p>Example:</p>

<pre>    my $records = $pp-&gt;TransactionSearch(
        StartDate =&gt; '2006-03-21T22:29:55Z',
        InvoiceID =&gt; '599294993',
    );
    for my $rec ( @$records ) {
        print &quot;Record:\n&quot;;
        print &quot;TransactionID: &quot; . $rec-&gt;{TransactionID} . &quot;\n&quot;;
        print &quot;Payer Email: &quot; . $rec-&gt;{Payer} . &quot;\n&quot;;
        print &quot;Amount: &quot; . $rec-&gt;{GrossAmount} . &quot;\n\n&quot;;
    }
</pre> <h3>ERROR HANDLING</h3>
<p>See the <b>ERROR HANDLING</b> section of Business::PayPal::API for information on handling errors.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>&lt;https://developer.paypal.com/en_US/pdf/PP_APIReference.pdf&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
