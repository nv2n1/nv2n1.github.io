---
title: "Business::PayPal::API::MassPay(3)"
name: "business-paypal-api-masspay"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api-masspay/"
description: "Business::PayPal::API::MassPay – PayPal MassPay API"
---

<p>Business::PayPal::API::MassPay – PayPal MassPay API</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API::MassPay;
    ## see Business::PayPal::API documentation for parameters
    my $pp = Business::PayPal::API::MassPay-&gt;new( ... );
    my %response = $pp-&gt;MassPay(
        EmailSubject =&gt; "Here's your moola",
        MassPayItems =&gt; [
            {   ReceiverEmail =&gt; 'joe@somewhere.tld',
                Amount        =&gt; '95.44',
                Note          =&gt; 'Thanks for your stuff!'
            },
            {   ReceiverEmail =&gt; 'bob@elsewhere.tld',
                Amount        =&gt; '15.31',
                Note          =&gt; 'We owe you one'
            },
        ]
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API::MassPay</b> implements PayPal's <b>Mass Pay</b> API using SOAP::Lite to make direct API calls to PayPal's SOAP API server. It also implements support for testing via PayPal's <i>sandbox</i>. Please see Business::PayPal::API for details on using the PayPal sandbox.</p> <h3>MassPay</h3>
<p>Implements PayPal's <b>Mass Pay</b> API call. Supported parameters include:</p>

<pre>  EmailSubject
  MassPayItems
</pre>
<p>The <b>MassPayItem</b> parameter is a list reference of hashrefs, each containing the following fields:</p>

<pre>  ReceiverEmail
  Amount
  UniqueId
  Note
</pre>
<p>as described in the PayPal &quot;Web Services API Reference&quot; document.</p>
<p>Returns a hash containing the generic response structure (as per the PayPal Web Services API).</p>
<p>Example:</p>

<pre>  my %resp = $pp-&gt;MassPay( EmailSubject =&gt; &quot;This is the subject&quot;,
                           MassPayItems =&gt; [ { ReceiverEmail =&gt; 'joe@test.tld',
                                               Amount =&gt; '24.00',
                                               UniqueId =&gt; &quot;123456&quot;,
                                               Note =&gt; &quot;Enjoy the money. Don't spend it all in one place.&quot; } ] );
  unless( $resp{Ack} !~ /Success/ ) {
    die &quot;Failed: &quot; . $resp{Errors}[0]{LongMessage} . &quot;\n&quot;;
  }
</pre> <h3>ERROR HANDLING</h3>
<p>See the <b>ERROR HANDLING</b> section of <b>Business::PayPal::API</b> for information on handling errors.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>&lt;https://developer.paypal.com/en_US/pdf/PP_APIReference.pdf&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
