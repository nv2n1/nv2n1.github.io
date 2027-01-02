---
title: "Business::PayPal::API::RefundTransaction(3)"
name: "business-paypal-api-refundtransaction"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-refundtransaction/"
description: "Business::PayPal::API::RefundTransaction – PayPal RefundTransaction API"
---

<p>Business::PayPal::API::RefundTransaction – PayPal RefundTransaction API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API::RefundTransaction;
    ## see Business::PayPal::API documentation for parameters
    my $pp = Business::PayPal::API::RefundTransaction-&gt;new( ... );
    my %response = $pp-&gt;RefundTransaction(
        TransactionID =&gt; $transid,
        RefundType    =&gt; 'Full',
        Memo          =&gt; "Please come again!"
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::RefundTransaction</b> implements PayPal's <b>RefundTransaction</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>RefundTransaction</h3>
<p>Implements PayPal's <b>RefundTransaction</b> API call. Supported parameters include:</p>

<pre>  TransactionID
  RefundType (defaults to 'Full' if not supplied)
  Amount
  Memo
  currencyID (defaults to 'USD' if not supplied)
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document. The default <b>currencyID</b> setting is 'USD' if not otherwise specified. The default <b>RefundType</b> setting is 'Full' if not otherwise specified.</p>
<p>If <b>RefundType</b> is set to 'Full', <b>Amount</b> is ignored (even if set). If <b>RefundType</b> is set to 'Partial', <b>Amount</b> is required.</p>
<p>Returns a hash containing the results of the transaction. The <b>Ack</b> element is likely the only useful return value at the time of this revision (the Nov. 2005 errata to the Web Services API indicates that the documented fields 'TransactionID', 'GrossAmount', etc. are <i>not</i> returned with this API call).</p>
<p>Example:</p>

<pre>  my %resp = $pp-&gt;RefundTransaction( TransactionID =&gt; $trans_id,
                                     RefundType    =&gt; 'Partial',
                                     Amount        =&gt; '15.00', );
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
