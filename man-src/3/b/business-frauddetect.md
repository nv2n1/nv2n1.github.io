---
title: "Business::FraudDetect(3)"
name: "business-frauddetect"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-frauddetect/"
description: "Business::FraudDetect – A cohort to Business::OnlinePayment"
---

<p>Business::FraudDetect – A cohort to Business::OnlinePayment</p> <h2>SYNOPSIS</h2>
<pre><code>  my %processor_info = ( fraud_detection =&gt; 'preCharge',
                         maximum_fraud_score =&gt; 500,
                         preCharge_id =&gt; '1000000000000001',
                         preCharge_security1 =&gt; 'abcdef0123',
                         preCharge_security2 =&gt; '3210fedcba',
                        )
  my $transaction = new Business::OnlinePayment($processor, %processor_info);
  $transaction-&gt;content(
                        type       =&gt; 'Visa',
                        amount     =&gt; '49.95',
                        cardnumber =&gt; '1234123412341238',
                        expiration =&gt; '0100',
                        name       =&gt; 'John Q Doe',
                       );
  $transaction-&gt;submit();
  if($transaction-&gt;is_success()) {
    print "Card processed successfully: ".$transaction-&gt;authorization()."\n";
  } else {
    print "Card was rejected: ".$transaction-&gt;error_message()."\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a module that adds functionality to Business::OnlinePayment. See Business::OnlinePayment.</p>
<p>The user instantiates a Business::OnlinePayment object per usual, adding in three processor directives</p>
<ul> <li>fraud_detection <p>Which Fraud Detection module to use.</p> </li> <li>maximum_fraud_score <p>FraudDetection drivers are expected to return a numeric &quot;risk&quot; factor, this parameter allows you to set the threshold to reject the transaction based on that risk. Higher numbers are &quot;riskier&quot; transactions.</p> </li> <li>other driver-specific parameters. <p>Consult the specific Fraud Detection module you intend to use for its required parameters.</p> </li>
</ul>
<p>The $tx-&gt;<b>submit()</b> method is overridden to interpose a FraudDetection phase. A subordinate object is created using the same content as the parent OnlinePayment object, and a <i>Fraud Detect</i> action is run against that subordinate object. If the resulting fraud score is less than or equal to the maximum_risk parameter, the parent transaction will be allowed to proceed. Otherwise, a failure state will exist with a suitable error message.</p> <h2>METHODS</h2>
<p>This module provides no new methods. It does, however override the submit method to interpose an additional Fraud Detection phase.</p> <h2>AUTHORS</h2>
<p>Original author: Lawrence Statton &lt;lawrence@cluon.com&gt;</p>
<p>Current maintainer: Ivan Kohler &lt;ivan-bop@420.am&gt; as part of the Business::OnlinePayment distribution.</p> <h2>DISCLAIMER</h2>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>Business::OnlinePayment, http://perl.business/onlinepayment</p>
