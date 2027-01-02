---
title: "Business::FraudDetect::preCharge(3)"
name: "business-frauddetect-precharge"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-frauddetect-precharge/"
description: "Business::FraudDetect::preCharge – backend for Business::FraudDetect (part of Business::OnlinePayment)"
---

<p>Business::FraudDetect::preCharge – backend for Business::FraudDetect (part of Business::OnlinePayment)</p> <h2>SYNOPSIS</h2>
<pre><code> use Business::OnlinePayment
 my $tx = new Business::OnlinePayment ( 'someGateway',
                                        fraud_detect =&gt; 'preCharge',
                                        maximum_fraud_score =&gt; 500,
                                        preCharge_id =&gt; '1000000000000001',
                                        preCharge_security1 =&gt; 'abcdef0123',
                                        preCharge_security2 =&gt; '3210fedcba',
                                       );
 $tx-&gt;content(  
    first_name =&gt; 'Larry Walton',
    last_name =&gt; 'Sanders',
    login =&gt; 'testdrive',
    password =&gt; '',
    action =&gt; 'Normal Authorization',
    type =&gt; 'VISA',
    state =&gt; 'MA',
    zip =&gt; '02145',
    country =&gt; 'US',
    phone =&gt; '617 555 8900',
    email =&gt; 'lws@sanders.com',
    ip_address =&gt; '18.62.0.6',
    card_number =&gt; '4111111111111111',
    expiration =&gt; '0307',
    amount =&gt; '25.00',
    );
 $tx-&gt;submit();
 if ($tx-&gt;is_success()) {
    # successful charge
    my $score = $tx-&gt;fraud_score;
    my $id = $tx-&gt;fraud_transaction_id;
       #returns the preCharge transaction id
 } else {
    # unsucessful 
    my $score = $tx-&gt;fraud_score;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a driver for the preCharge Risk Management Solutions API Version 1.7 (16 Jan 2006).</p>
<p>See Business::OnlinePayment and Business::FraudDetect for more information.</p> <h2>CONSTRUCTION</h2>
<p>Whe constructing the Business::OnlinePayment object, three risk management parameters must be included for the preCharge object to be properly constructed.</p>
<ul> <li>precharge_id <p>This field is called &quot;merchant_id&quot; in the preCharge API manual</p> </li> <li>precharge_security1 <p>This field is called &quot;security_1&quot; in the preCharge API manual</p> </li> <li>precharge_secuirty2 <p>This field is called &quot;security_2&quot; in the preCharge API manual</p> </li>
</ul> <h2>METHODS</h2>
<p>This module provides no public methods.</p> <h2>AUTHORS</h2>
<p>Lawrence Statton &lt;lawrence@cluon.com&gt;</p>
<p>Jason Hall &lt;jayce@lug-nut.com&gt;</p> <h2>DISCLAIMER</h2>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>http://420.am/business-onlinepayment</p>
