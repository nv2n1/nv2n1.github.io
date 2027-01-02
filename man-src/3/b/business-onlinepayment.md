---
title: "Business::OnlinePayment(3)"
name: "business-onlinepayment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-onlinepayment/"
description: "Business::OnlinePayment – Perl extension for online payment processing"
---

<p>Business::OnlinePayment – Perl extension for online payment processing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::OnlinePayment;
  
  my $transaction = new Business::OnlinePayment($processor, %processor_info);
  $transaction-&gt;content(
                        type        =&gt; 'Visa',
                        amount      =&gt; '49.95',
                        card_number =&gt; '1234123412341238',
                        expiration  =&gt; '06/15',
                        name        =&gt; 'John Q Doe',
                       );
  eval { $transaction-&gt;submit(); };
  if ( $@ ) {
    print "$processor error: $@\n";
  } else {
  
    if ( $transaction-&gt;is_success() ) {
      print "Card processed successfully: ". $transaction-&gt;authorization()."\n";
    } else {
      print "Card was rejected: ". $transaction-&gt;error_message(). "\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Business::OnlinePayment is a generic module for processing payments through online credit card processors, electronic cash systems, etc.</p> <h2>CONSTRUCTOR</h2> <h3>new($processor, %processor_options)</h3>
<p>Create a new Business::OnlinePayment object, $processor is required, and defines the online processor to use. If necessary, processor options can be specified, currently supported options are 'Server', 'Port', and 'Path', which specify how to find the online processor (https://server:port/path), but individual processor modules should supply reasonable defaults for this information, override the defaults only if absolutely necessary (especially path), as the processor module was probably written with a specific target script in mind.</p> <h2>TRANSACTION SETUP METHODS</h2> <h3>content(%content)</h3>
<p>The information necessary for the transaction, this tends to vary a little depending on the processor, so we have chosen to use a system which defines specific fields in the frontend which get mapped to the correct fields in the backend. The currently defined fields are:</p>
<p><i>PROCESSOR FIELDS</i></p>
<dl> 
<dt>login</dt> 
<dd>Your login name to use for authentication to the online processor.</dd> 
<dt>password</dt> 
<dd>Your password to use for authentication to the online processor.</dd>
</dl>
<p><i>REQUIRED TRANSACTION FIELDS</i></p>
<dl> 
<dt>type</dt> 
<dd>Transaction type, supported types are: CC (credit card), ECHECK (electronic check) and LEC (phone bill billing). Deprecated types are: Visa, MasterCard, American Express, Discover, Check. Not all processors support all transaction types.</dd> 
<dt>action</dt> 
<dd>What action being taken by this transaction. Currently available are:</dd>
</dl> <dl> 
<dt>Normal Authorization</dt> 
 
<dt>Authorization Only</dt> 
 
<dt>Post Authorization</dt> 
 
<dt>Reverse Authorization</dt> 
 
<dt>Void</dt> 
 
<dt>Credit</dt> 
 
<dt>Tokenize</dt> 
 
<dt>Recurring Authorization</dt> 
 
<dt>Modify Recurring Authorization</dt> 
 
<dt>Cancel Recurring Authorization</dt> 

</dl> 
<dl> 
<dt>amount</dt> 
<dd>The amount of the transaction. No dollar signs or currency identifiers, just a whole or floating point number (i.e. 26, 26.1 or 26.13).</dd>
</dl>
<p><i>OPTIONAL TRANSACTION FIELDS</i></p>
<dl> 
<dt>partial_auth</dt> 
<dd>If you are prepared to handle partial authorizations (see <b>partial_auth_amount()</b> <br/> in TRANSACTION RESULT FIELDS), pass a true value in this field to enable them. <p>If this flag is not set, a partial authorization will be immediately reversed or voided.</p> </dd> 
<dt>description</dt> 
<dd>A description of the transaction (used by some processors to send information to the client, normally not a required field).</dd> 
<dt>invoice_number</dt> 
<dd>An invoice number, for your use and not normally required, many processors require this field to be a numeric only field.</dd> 
<dt>po_number</dt> 
<dd>Purchase order number (normally not required).</dd> 
<dt>tax</dt> 
<dd>Tax amount (portion of amount field, not added to it).</dd> 
<dt>freight</dt> 
<dd>Freight amount (portion of amount field, not added to it).</dd> 
<dt>duty</dt> 
<dd>Duty amount (portion of amount field, not added to it).</dd> 
<dt>tax_exempt</dt> 
<dd>Tax exempt flag (i.e. TRUE, FALSE, T, F, YES, NO, Y, N, 1, 0).</dd> 
<dt>currency</dt> 
<dd>Currency, specified as an ISO 4217 three-letter code, such as USD, CAD, EUR, AUD, DKK, GBP, JPY, NZD, etc.</dd>
</dl>
<p><i>CUSTOMER INFO FIELDS</i></p>
<dl> 
<dt>customer_id</dt> 
<dd>A customer identifier, again not normally required.</dd> 
<dt>name</dt> 
<dd>The customer's name, your processor may not require this.</dd> 
<dt>first_name</dt> 
 
<dt>last_name</dt> 
<dd>The customer's first and last name as separate fields.</dd> 
<dt>company</dt> 
<dd>The customer's company name, not normally required.</dd> 
<dt>address</dt> 
<dd>The customer's address (your processor may not require this unless you are requiring AVS Verification).</dd> 
<dt>city</dt> 
<dd>The customer's city (your processor may not require this unless you are requiring AVS Verification).</dd> 
<dt>state</dt> 
<dd>The customer's state (your processor may not require this unless you are requiring AVS Verification).</dd> 
<dt>zip</dt> 
<dd>The customer's zip code (your processor may not require this unless you are requiring AVS Verification).</dd> 
<dt>country</dt> 
<dd>Customer's country.</dd> 
<dt>ship_first_name</dt> 
 
<dt>ship_last_name</dt> 
 
<dt>ship_company</dt> 
 
<dt>ship_address</dt> 
 
<dt>ship_city</dt> 
 
<dt>ship_state</dt> 
 
<dt>ship_zip</dt> 
 
<dt>ship_country</dt> 
<dd>These shipping address fields may be accepted by your processor. Refer to the description for the corresponding non-ship field for general information on each field.</dd> 
<dt>phone</dt> 
<dd>Customer's phone number.</dd> 
<dt>fax</dt> 
<dd>Customer's fax number.</dd> 
<dt>email</dt> 
<dd>Customer's email address.</dd> 
<dt>customer_ip</dt> 
<dd>IP Address from which the transaction originated.</dd>
</dl>
<p><i>CREDIT CARD FIELDS</i></p>
<dl> 
<dt>card_number</dt> 
<dd>Credit card number.</dd> 
<dt>expiration</dt> 
<dd>Credit card expiration, MM/YY.</dd> 
<dt>cvv2</dt> 
<dd>CVV2 number (also called CVC2 or CID) is a three- or four-digit security code used to reduce credit card fraud.</dd> 
<dt>card_token</dt> 
<dd>If supported by your gateway, you can pass a card_token instead of a card_number and expiration.</dd> 
<dt>track1</dt> 
<dd>Track 1 on the magnetic stripe (Card present only)</dd> 
<dt>track2</dt> 
<dd>Track 2 on the magnetic stripe (Card present only)</dd> 
<dt>recurring_billing</dt> 
<dd>Recurring billing flag</dd>
</dl>
<p><i>ELECTRONIC CHECK FIELDS</i></p>
<dl> 
<dt>account_number</dt> 
<dd>Bank account number</dd> 
<dt>routing_code</dt> 
<dd>Bank's routing code</dd> 
<dt>account_type</dt> 
<dd>Account type. Can be (case-insensitive): <b>Personal Checking</b>, <b>Personal Savings</b>, <b>Business Checking</b> or <b>Business Savings</b>.</dd> 
<dt>nacha_sec_code</dt> 
<dd>NACHA SEC Code for US ACH transactions. 'PPD' indicates customer signed a form giving authorization for the charge, 'CCD' same for a business checking/savings account, 'WEB' for online transactions where a box was checked authorizing the charge, and 'TEL' for authorization via recorded phone call (NACHA script required).</dd> 
<dt>account_name</dt> 
<dd>Account holder's name.</dd> 
<dt>bank_name</dt> 
<dd>Bank name.</dd> 
<dt>bank_city</dt> 
<dd>Bank city.</dd> 
<dt>bank_state</dt> 
<dd>Bank state.</dd> 
<dt>check_type</dt> 
<dd>Check type.</dd> 
<dt>customer_org</dt> 
<dd>Customer organization type.</dd> 
<dt>customer_ssn</dt> 
<dd>Customer's social security number.</dd> 
<dt>license_num</dt> 
<dd>Customer's driver's license number.</dd> 
<dt>license_dob</dt> 
<dd>Customer's date of birth.</dd>
</dl>
<p><i>FOLLOW-UP TRANSACTION FIELDS</i></p>
<p>These fields are used in follow-up transactions related to an original transaction (Post Authorization, Reverse Authorization, Void, Credit).</p>
<dl> 
<dt>authorization</dt> 
 
<dt>order_number</dt> 
 
<dt>txn_date</dt> 

</dl>
<p><i>RECURRING BILLING FIELDS</i></p>
<dl> 
<dt>interval</dt> 
<dd>Interval expresses the amount of time between billings: digits, whitespace and units (currently &quot;days&quot; or &quot;months&quot; in either singular or plural form).</dd> 
<dt>start</dt> 
<dd>The date of the first transaction (used for processors which allow delayed start) expressed as YYYY-MM-DD.</dd> 
<dt>periods</dt> 
<dd>The number of cycles of interval length for which billing should occur (inclusive of 'trial periods' if the processor supports recurring billing at more than one rate)</dd>
</dl> <h3><b>test_transaction()</b></h3>
<p>Most processors provide a test mode, where submitted transactions will not actually be charged or added to your batch, calling this function with a true argument will turn that mode on if the processor supports it, or generate a fatal error if the processor does not support a test mode (which is probably better than accidentally making real charges).</p> <h3><b>require_avs()</b></h3>
<p>Providing a true argument to this module will turn on address verification (if the processor supports it).</p> <h2>TRANSACTION SUBMISSION METHOD</h2> <h3><b>submit()</b></h3>
<p>Submit the transaction to the processor for completion.</p>
<p>If there is a gateway communication error or other &quot;meta&quot; , the submit method will throw a fatal exception. You can catch this with eval {} if you would like to treat gateway co</p> <h2>TRANSACTION RESULT METHODS</h2> <h3><b>is_success()</b></h3>
<p>Returns true if the transaction was approved by the gateway, false if it was submitted but not approved, or undef if it has not been submitted yet.</p> <h3><b>partial_auth_amount()</b></h3>
<p>If this transaction was a partial authorization (i.e. successful, but less than the requested amount was processed), then the amount processed is returned in this field.</p>
<p>(When is_success is true but this field is empty or 0, that indicates a normal full authorization for the entire requested amount.)</p> <h3><b>error_message()</b></h3>
<p>If the transaction has been submitted but was not accepted, this function will return the provided error message (if any) that the processor returned.</p> <h3><b>failure_status()</b></h3>
<p>If the transaction failed, it can optionally return a specific failure status (normalized, not gateway-specific). Currently defined statuses are: &quot;expired&quot;, &quot;nsf&quot; (non-sufficient funds), &quot;stolen&quot;, &quot;pickup&quot;, &quot;blacklisted&quot; and &quot;declined&quot; (card/transaction declines only, not other errors).</p>
<p>Note that not all processor modules support this, and that if supported, it may not be set for all declines.</p> <h3><b>authorization()</b></h3>
<p>If the transaction has been submitted and accepted, this function will provide you with the authorization code that the processor returned. Store this if you would like to run inquiries or refunds on the transaction later.</p> <h3><b>order_number()</b></h3>
<p>The unique order number for the transaction generated by the gateway. Store this if you would like to run inquiries or refunds on the transaction later.</p> <h3><b>card_token()</b></h3>
<p>If supported by your gateway, a card_token can be used in a subsequent transaction to refer to a card number.</p> <h3><b>txn_date()</b></h3>
<p>Transaction date, as returned by the gateway. Required by some gateways for follow-up transactions. Store this if you would like to run inquiries or refunds on the transaction later.</p> <h3><b>fraud_score()</b></h3>
<p>Retrieve or change the fraud score from any Business::FraudDetect plugin</p> <h3><b>fraud_transaction_id()</b></h3>
<p>Retrieve or change the transaction id from any Business::FraudDetect plugin</p> <h3><b>response_code()</b></h3> <h3><b>response_headers()</b></h3> <h3><b>response_page()</b></h3>
<p>These three fields are set by some processors (especially those which use HTTPS) when the transaction fails at the communication level rather than as a transaction.</p>
<p>response_code is the HTTP response code and message, i.e. '500 Internal Server Error'.</p>
<p>response_headers is a hash reference of the response headers</p>
<p>response_page is the raw content.</p> <h3><b>result_code()</b></h3>
<p>Returns the precise result code that the processor returned, these are normally one letter codes that don't mean much unless you understand the protocol they speak, you probably don't need this, but it's there just in case.</p> <h3><b>avs_code()</b></h3> <h3><b>cvv2_response()</b></h3> <h2>MISCELLANEOUS INTERNAL METHODS</h2> <h3><b>transaction_type()</b></h3>
<p>Retrieve the transaction type (the 'type' argument to <b>contents()</b>). Generally only used internally, but provided in case it is useful.</p> <h3><b>server()</b></h3>
<p>Retrieve or change the processor submission server address (CHANGE AT YOUR OWN RISK).</p> <h3><b>port()</b></h3>
<p>Retrieve or change the processor submission port (CHANGE AT YOUR OWN RISK).</p> <h3><b>path()</b></h3>
<p>Retrieve or change the processor submission path (CHANGE AT YOUR OWN RISK).</p> <h2>HELPER METHODS FOR GATEWAY MODULE AUTHORS</h2> <h3>build_subs( @sub_names )</h3>
<p>Build setter/getter subroutines for new return values.</p> <h3>get_fields( @fields )</h3>
<p>Get the named fields if they are defined.</p> <h3>remap_fields( %map )</h3>
<p>Remap field content (and stuff it back into content).</p> <h3>required_fields( @fields )</h3>
<p>Croaks if any of the required fields are not present.</p> <h3>dump_contents</h3> <h3>silly_bool( $value )</h3>
<p>Returns 1 if the value starts with y, Y, t or T. Returns 0 if the value starts with n, N, f or F. Otherwise returns the value itself.</p>
<p>Use this for handling boolean content like tax_exempt.</p> <h2>AUTHORS</h2>
<p>(v2 series)</p>
<p>Jason Kohles, email@jasonkohles.com</p>
<p>(v3 rewrite)</p>
<p>Ivan Kohler &lt;ivan-business-onlinepayment@420.am&gt;</p>
<p>Phil Lobbes &lt;phil at perkpartners dot com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 Jason Kohles Copyright (c) 2004 Ivan Kohler Copyright (c) 2007-2018 Freeside Internet Services, Inc.</p>
<p>All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>HOMEPAGE</h2>
<p>Homepage: http://perl.business/onlinepayment</p>
<p>Development: http://perl.business/onlinepayment/ng.html</p> <h2>MAILING LIST</h2>
<p>Please direct current development questions, patches, etc. to the mailing list: http://mail.freeside.biz/cgi-bin/mailman/listinfo/bop-devel/</p> <h2>REPOSITORY</h2>
<p>The code is available from our public git repository:</p>

<pre>  git clone git://git.freeside.biz/Business-OnlinePayment.git
</pre>
<p>Or on the web:</p>

<pre>  http://git.freeside.biz/gitweb/?p=Business-OnlinePayment.git
  Or:
  http://git.freeside.biz/cgit/Business-OnlinePayment.git
</pre>
<p>Many (but by no means all!) processor plugins are also available in the same repository, see:</p>

<pre>  http://git.freeside.biz/gitweb/
  Or:
  http://git.freeside.biz/cgit/
</pre> <h2>DISCLAIMER</h2>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>http://perl.business/onlinepayment</p>
<p>For verification of credit card checksums, see Business::CreditCard.</p>
