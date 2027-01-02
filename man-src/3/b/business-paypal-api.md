---
title: "Business::PayPal::API(3)"
name: "business-paypal-api"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-paypal-api/"
description: "Business::PayPal::API – PayPal API"
---

<p>Business::PayPal::API – PayPal SOAP API client with sandbox support</p> <h2>VERSION</h2>
<p>version 0.77</p> <h2>SYNOPSIS</h2>
<pre><code>    use Business::PayPal::API qw( ExpressCheckout GetTransactionDetails );
    ## certificate authentication
    my $pp = Business::PayPal::API-&gt;new(
        Username       =&gt; 'my_api1.domain.tld',
        Password       =&gt; 'this_is_my_password',
        PKCS12File     =&gt; '/path/to/cert.pkcs12',
        PKCS12Password =&gt; '(pkcs12 password)',
        sandbox        =&gt; 1,
    );
    ## PEM cert authentication
    my $pp = Business::PayPal::API-&gt;new(
        Username =&gt; 'my_api1.domain.tld',
        Password =&gt; 'this_is_my_password',
        CertFile =&gt; '/path/to/cert.pem',
        KeyFile  =&gt; '/path/to/cert.pem',
        sandbox  =&gt; 1,
    );
    ## 3-token (Signature) authentication
    my $pp = Business::PayPal::API-&gt;new(
        Username =&gt; 'my_api1.domain.tld',
        Password =&gt; 'Xdkis9k3jDFk39fj29sD9',    ## supplied by PayPal
        Signature =&gt;
            'f7d03YCpEjIF3s9Dk23F2V1C1vbYYR3ALqc7jm0UrCcYm-3ksdiDwjfSeii', ## ditto
        sandbox =&gt; 1,
    );
    my %response = $pp-&gt;SetExpressCheckout( ... );</code></pre><h2>DESCRIPTION</h2>
<p><b>Business::PayPal::API</b> supports both certificate authentication and the new 3-token &quot;Signature&quot; authentication.</p>
<p>It also supports PayPal's development <i>sandbox</i> for testing. See the <b>sandbox</b> parameter to <b></b><b>new()</b><b></b> below for details.</p>
<p><b>Business::PayPal::API</b> can import other <b>API</b> derived classes:</p>

<pre>  use Business::PayPal::API qw( RefundTransaction );
</pre>
<p>This allows for much more concise and intuitive usage. For example, these two statements are equivalent:</p>

<pre>  use Business::PayPal::API::RefundTransaction;
  my $pp = Business::PayPal::API::RefundTransaction-&gt;new( ... );
  $pp-&gt;RefundTransaction( ... );
</pre>
<p>and more concisely:</p>

<pre>  use Business::PayPal::API qw( RefundTransaction );
  my $pp = Business::PayPal::API-&gt;new( ... );
  $pp-&gt;RefundTransaction( ... );
</pre>
<p>The advantage of this becomes clear when you need to use multiple API calls in your program; this allows you to use the same object to invoke the various methods, instead of creating a new object for each subclass. Here is an example of a <b>API</b> object used to invoke various PayPal APIs with the same object:</p>

<pre>  use Business::PayPal::API qw( GetTransactionDetails
                                TransactionSearch
                                RefundTransaction );
  my $pp = Business::PayPal::API-&gt;new( ... );
  my $records = $pp-&gt;TransactionSearch( ... );
  my %details = $pp-&gt;GetTransactionDetails( ... );
  my %resp = $pp-&gt;RefundTransaction( ... );
</pre>
<p>However, you may certainly use just the subclass if that's all you need. Every subclass should work as its own self-contained API.</p>
<p>For details on <b>Business::PayPal::API::*</b> subclasses, see each subclass's individual documentation.</p> <h3>new</h3>
<p>Creates a new <b>Business::PayPal::API</b> object.</p>
<p>A note about certificate authentication: PayPal (and this module) support either PKCS#12 certificate authentication or PEM certificate authentication. See options below.</p>
<dl> 
<dt><b>Username</b></dt> 
<dd>Required. This is the PayPal API username, usually in the form of 'my_api1.mydomain.tld'. You can find or create your API credentials by logging into PayPal (if you want to do testing, as you should, you should also create a developer sandbox account) and going to:  <pre>  My Account -&gt; Profile -&gt; API Access -&gt; Request API Credentials
    </pre> <p>Please see the <i>PayPal API Reference</i> and <i>PayPal Sandbox User</i> <i>Guide</i> for details on creating a PayPal business account and sandbox account for testing.</p> </dd> 
<dt><b>Password</b></dt> 
<dd>Required. If you use certificate authentication, this is the PayPal API password created when you setup your certificate. If you use 3-token (Signature) authentication, this is the password PayPal assigned you, along with the &quot;API User Name&quot; and &quot;Signature Hash&quot;.</dd> 
<dt><b>Subject</b></dt> 
<dd>Optional. This is used by PayPal to authenticate 3rd party billers using your account. See the documents in &quot;SEE ALSO&quot;.</dd> 
<dt><b>Signature</b></dt> 
<dd>Required for 3-token (Signature) authentication. This is the &quot;Signature Hash&quot; you received when you did &quot;Request API Credentials&quot; in your PayPal Business Account.</dd> 
<dt><b>PKCS12File</b></dt> 
<dd>Required for PKCS#12 certificate authentication, unless the <b>HTTPS_PKCS12_FILE</b> environment variable is already set. <p>This contains the path to your private key for PayPal authentication. It is used to set the <b>HTTPS_PKCS12_FILE</b> environment variable. You may set this environment variable yourself and leave this field blank.</p> </dd> 
<dt><b>PKCS12Password</b></dt> 
<dd>Required for PKCS#12 certificate authentication, unless the <b>HTTPS_PKCS12_PASSWORD</b> environment variable is already set. <p>This contains the PKCS#12 password for the key specified in <b>PKCS12File</b>. It is used to set the <b>HTTPS_PKCS12_PASSWORD</b> environment variable. You may set this environment variable yourself and leave this field blank.</p> </dd> 
<dt><b>CertFile</b></dt> 
<dd>Required for PEM certificate authentication, unless the HTTPS_CERT_FILE environment variable is already set. <p>This contains the path to your PEM format certificate given to you from PayPal (and accessible in the same location that your Username and Password and/or Signature Hash are found) and is used to set the <b>HTTPS_CERT_FILE</b> environment variable. You may set this environment variable yourself and leave this field blank.</p> <p>You may combine both certificate and private key into one file and set <b>CertFile</b> and <b>KeyFile</b> to the same path.</p> </dd> 
<dt><b>KeyFile</b></dt> 
<dd>Required for PEM certificate authentication, unless the HTTPS_KEY_FILE environment variable is already set. <p>This contains the path to your PEM format private key given to you from PayPal (and accessible in the same location that your Username and Password and/or Signature Hash are found) and is used to set the <b>HTTPS_KEY_FILE</b> environment variable. You may set this environment variable yourself and leave this field blank.</p> <p>You may combine both certificate and private key into one file and set <b>CertFile</b> and <b>KeyFile</b> to the same path.</p> </dd> 
<dt><b>sandbox</b></dt> 
<dd>Required. If set to true (default), <b>Business::PayPal::API</b> will connect to PayPal's development sandbox, instead of PayPal's live site. *You must explicitly set this to false (0) to access PayPal's live site*. <p>If you use PayPal's development sandbox for testing, you must have already signed up as a PayPal developer and created a Business sandbox account and a Buyer sandbox account (and make sure both of them have <b>Verified</b> status in the sandbox).</p> <p>When testing with the sandbox, you will use different usernames, passwords, and certificates (if using certificate authentication) than you will when accessing PayPal's live site. Please see the PayPal documentation for details. See &quot;SEE ALSO&quot; for references.</p> <p>PayPal's sandbox reference:</p> <p>&lt;https://www.paypal.com/IntegrationCenter/ic_sandbox.html&gt;</p> </dd> 
<dt><b>proxy_url</b></dt> 
<dd>Optional. When set, the proxy at the specified URL will be used for outbound connections.</dd> 
<dt><b>timeout</b></dt> 
<dd>Optional. Set the timeout in seconds. Defaults to 30 seconds.</dd>
</dl> <h2>NAME</h2>
<p>Business::PayPal::API - PayPal API</p> <h2>ERROR HANDLING</h2>
<p>Every API call should return an <b>Ack</b> response, whether <i>Success</i>, <i>Failure</i>, or otherwise (depending on the API call). If it returns any non-success value, you can find an <i>Errors</i> entry in your return hash, whose value is an arrayref of hashrefs:</p>

<pre> [ { ErrorCode =&gt; 10002,
     LongMessage =&gt; &quot;Invalid security header&quot; },
   { ErrorCode =&gt; 10030,
     LongMessage =&gt; &quot;Some other error&quot; }, ]
</pre>
<p>You can retrieve these errors like this:</p>

<pre>  %response = $pp-&gt;doSomeAPICall();
  if( $response{Ack} ne 'Success' ) {
      for my $err ( @{$response{Errors}} ) {
          warn &quot;Error: &quot; . $err-&gt;{LongMessage} . &quot;\n&quot;;
      }
  }
</pre> <h2>TESTING</h2>
<p>Testing the <b>Business::PayPal::API::*</b> modules requires that you create a file containing your PayPal Developer Sandbox authentication credentials (e.g., API certificate authentication or 3-Token authentication signature, etc.) and setting the <b>WPP_TEST</b> environment variable to point to this file.</p>
<p>The format for this file is as follows:</p>

<pre>  Username = your_api.username.com
  Password = your_api_password
</pre>
<p>and then ONE of the following options:</p>

<pre>  a) supply 3-token authentication signature
      Signature = xxxxxxxxxxxxxxxxxxxxxxxx
  b) supply PEM certificate credentials
      CertFile = /path/to/cert_key_pem.txt
      KeyFile  = /path/to/cert_key_pem.txt
  c) supply PKCS#12 certificate credentials
      PKCS12File = /path/to/cert.p12
      PKCS12Password = pkcs12_password
</pre>
<p>You may also set the appropriate HTTPS_* environment variables for b) and c) above (e.g., HTTPS_CERT_FILE, HTTPS_KEY_FILE, HTTPS_PKCS12_File, HTTPS_PKCS12_PASSWORD) in lieu of putting this information in a file.</p>
<p>Then use &quot;WPP_TEST=my_auth.txt make test&quot; (for Bourne shell derivates) or &quot;setenv WPP_TEST my_auth.txt &amp;&amp; make test&quot; (for C-shell derivates).</p>
<p>See 'auth.sample.*' files in this package for an example of the file format. Variables are case-*sensitive*.</p>
<p>Any of the following variables are recognized:</p>

<pre>  Username Password Signature Subject
  CertFile KeyFile PKCS12File PKCS12Password
  BuyerEmail
</pre>
<p>Note: PayPal authentication may <i>fail</i> if you set the certificate environment variables and attempt to connect using 3-token authentication (i.e., PayPal will use the first authentication credentials presented to it, and if they fail, the connection is aborted).</p> <h2>TROUBLESHOOTING</h2> <h3>PayPal Authentication Errors</h3>
<p>If you are experiencing PayPal authentication errors (e.g., &quot;Security header is not valid&quot;, &quot;SSL negotiation failed&quot;, etc.), you should make sure:</p>

<pre>   * your username and password match those found in your PayPal
     Business account sandbox (this is not the same as your regular
     account).
   * you're not trying to use your live username and password for
     sandbox testing and vice versa.
   * you are using a US Business Sandbox account, you may also need to have
     &quot;PayPal Payments Pro&quot; enabled.
   * if the sandbox works but &quot;live&quot; does not, make sure you've turned
     off the 'sandbox' parameter correctly. Otherwise you'll be
     passing your PayPal sandbox credentials to PayPal's live site
     (which won't work).
   * if you use certificate authentication, your certificate must be
     the correct one (live or sandbox) depending on what you're doing.
   * if you use 3-Token authentication (i.e., Signature), you don't
     have any B&lt;PKCS12*&gt; parameters or B&lt;CertFile&gt; or B&lt;KeyFile&gt;
     parameters in your constructor AND that none of the corresponding
     B&lt;HTTPS_*&gt; environment variables are set. PayPal prefers
     certificate authentication since it occurs at connection time; if
     it fails, it will not try Signature authentication.
     Try clearing your environment:
         ## delete all HTTPS, SSL env
         delete $ENV{$_} for grep { /^(HTTPS|SSL)/ } keys %ENV;
         ## now put our own HTTPS env back in
         $ENV{HTTPS_CERT_FILE} = '/var/path/to/cert.pem';
         ## create our paypal object
         my $pp = Business::PayPal::API-&gt;new(...)
   * if you have already loaded Net::SSLeay (or IO::Socket::SSL), then
     Net::HTTPS will prefer to use IO::Socket::SSL. I don't know how
     to get SOAP::Lite to work with IO::Socket::SSL (e.g.,
     Crypt::SSLeay uses HTTPS_* environment variables), so until then,
     you can use this hack:
       local $IO::Socket::SSL::VERSION = undef;
       $pp-&gt;DoExpressCheckoutPayment(...);
     This will tell Net::HTTPS to ignore the fact that IO::Socket::SSL
     is already loaded for this scope and import Net::SSL (part of the
     Crypt::SSLeay package) for its 'configure()' method.
   * if you receive a message like &quot;500 Can't connect to
     api.sandbox.paypal.com:443 (Illegal seek)&quot;, you'll need to make
     sure you have Crypt::SSLeay installed. It seems that other crypto
     modules don't do the certificate authentication quite as well,
     and LWP needs this to negotiate the SSL connection with PayPal.
</pre>
<p>See the DEBUGGING section below for further hints.</p> <h3>PayPal Munging URLs</h3>
<p>PayPal seems to be munging my URLs when it returns.</p>
<p>SOAP::Lite follows the XML specification carefully, and encodes '&amp;' and '&lt;' characters before applying them to the SOAP document. PayPal does not properly URL-decode HTML entities '&amp;amp;' and '&amp;lt;' on the way back, so if you have an ampersand in your ReturnURL (for example), your customers will be redirected here:</p>

<pre>  http://domain.tld/prog?arg1=foo&amp;amp;arg2=bar
</pre>
<p>instead of here:</p>

<pre>  http://domain.tld/prog?arg1=foo&amp;arg2=bar
</pre>
<p>Solution:</p>
<p>Use CDATA tags to wrap your request:</p>

<pre>  ReturnURL =&gt; '&lt;![CDATA[http://domain.tld/prog?arg1=foo&amp;arg2=bar]]&gt;'
</pre>
<p>You may also use semicolons instead of ampersands to separate your URL arguments:</p>

<pre>  ReturnURL =&gt; 'http://domain.tld/prog?arg1=foo;arg2=bar'
</pre>
<p>(thanks to Ollie Ready)</p> <h2>DEBUGGING</h2>
<p>You can see the raw SOAP XML sent and received by <b>Business::PayPal::API</b> by setting its <b></b><b>$Debug</b><b></b> variable:</p>

<pre>  $Business::PayPal::API::Debug = 1;
  $pp-&gt;SetExpressCheckout( %args );
</pre>
<p>this will print the XML being sent, and dump a Perl data structure of the SOM received on STDERR (so check your error_log if running inside a web server).</p>
<p>If anyone knows how to turn a SOAP::SOM object into XML without setting <b></b><b>outputxml()</b><b></b>, let me know.</p> <h2>DEVELOPMENT</h2>
<p>If you are a developer wanting to extend <b>Business::PayPal::API</b> for other PayPal API calls, you can review any of the included modules (e.g., <i>RefundTransaction.pm</i> or <i>ExpressCheckout.pm</i>) for examples on how to do this until I have more time to write a more complete document.</p>
<p>But in a nutshell:</p>

<pre>  package Business::PayPal::API::SomeAPI;
  use 5.008001;
  use strict;
  use warnings;
  use SOAP::Lite 0.67;
  use Business::PayPal::API ();
  our @ISA = qw(Business::PayPal::API);
  our @EXPORT_OK = qw( SomeAPIMethod );
  sub SomeAPIMethod {
   ...
  }
</pre>
<p>Notice the <b></b><b>@EXPORT_OK</b><b></b> variable. This is <i>not</i> used by <b>Exporter</b> (we don't load Exporter at all): it is a special variable used by <b>Business::PayPal::API</b> to know which methods to import when <b>Business::PayPal::API</b> is run like this:</p>

<pre>  use Business::PayPal::API qw( SomeAPI );
</pre>
<p>That is, <b>Business::PayPal::API</b> will import any subroutine into its own namespace from the <b></b><b>@EXPORT_OK</b><b></b> array. Now it can be used like this:</p>

<pre>  use Business::PayPal::API qw( SomeAPI );
  my $pp = Business::PayPal::API-&gt;new( ... );
  $pp-&gt;SomeAPIMethod( ... );
</pre>
<p>Of course, we also do a 'use Business::PayPal::API' in the module so that it can be used as a standalone module, if necessary:</p>

<pre>  use Business::PayPal::API::SomeAPI;
  my $pp = Business::PayPal::API::SomeAPI-&gt;new( ... ); ## same args as superclass
  $pp-&gt;SomeAPIMethod( ... );
</pre>
<p>Adding the <b></b><b>@EXPORT_OK</b><b></b> array in your module allows your module to be used in the most convenient way for the given circumstances.</p> <h2>EXAMPLES</h2>
<p>Andy Spiegl &lt;paypalcheckout.Spiegl@kascada.com&gt; has kindly donated some example code (in German) for the ExpressCheckout API which may be found in the <i>eg</i> directory of this archive. Additional code examples for other APIs may be found in the <i>t</i> test directory.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>CAVEATS</h2>
<p>Because I haven't figured out how to make SOAP::Lite read the WSDL definitions directly and simply implement those (help, anyone?), I have essentially recreated all of those WSDL structures internally in this module.</p>
<p>(Note - 6 Oct 2006: SOAP::Lite's WSDL support is moving ahead, but slowly. The methods used by this API are considered &quot;best practice&quot; and are safe to use).</p>
<p>As with all web services, if PayPal stop supporting their API endpoint, this module *may stop working*. You can help me keep this module up-to-date if you notice such an event occurring.</p>
<p>Also, I didn't implement a big fat class hierarchy to make this module &quot;academically&quot; correct. You'll notice that I fudged colliding parameter names in <b>DoExpressCheckoutPayment</b> and similar fudging may be found in <b>GetTransactionDetails</b>. The good news is that this was written quickly, works, and is dead-simple to use. The bad news is that this sort of collision might occur again as more and more data is sent in the API (call it 'eBay API bloat'). I'm willing to take the risk this will be rare (PayPal--please make it rare!).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Wherein I acknowledge all the good folks who have contributed to this module in some way:</p>
<ul> <li>Daniel P. Hembree <p>for authoring the AuthorizationRequest, CaptureRequest, DirectPayments, ReauthorizationRequest, and VoidRequest extensions.</p> </li> <li>&lt;jshiles at base16consulting daught com&gt; <p>for finding some API typos in the ExpressCheckout API</p> </li> <li>Andy Spiegl &lt;paypalcheckout.Spiegl@kascada.com&gt; <p>for giving me the heads-up on PayPal's new 3-token auth URI and for a sample command-line program (found in the 'eg' directory) demonstrating the ExpressCheckout API.</p> </li> <li>Ollie Ready &lt;oready at drjays daught com&gt; <p>for the heads-up on the newest 3-token auth URI as well as a pile of documentation inconsistencies.</p> </li> <li>Michael Hendricks &lt;michael at ndrix daught org&gt; <p>for a patch that adds ShippingTotal to the DirectPayments module.</p> </li> <li>Erik Aronesty, Drew Simpson via rt.cpan.org (#28596) <p>for a patch to fix <b>getFields()</b> when multiple items are returned</p> </li> <li>Sebastian Böhm via email, SDC via rt.cpan.org (#38915) <p>for a heads-up that the PayPal documentation for MassPay API was wrong regarding the <i>UniqueId</i> parameter.</p> </li> <li>Jonathon Wright via email <p>for patches for <b>ExpressCheckout</b> and <b>RecurringPayments</b> that implement <i>BillingAgreement</i> and <i>DoReferenceTransaction</i> API calls.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>SOAP::Lite, PayPal User Guide &lt;https://developer.paypal.com/webapps/developer/docs/classic/products&gt;, PayPal API Reference &lt;https://developer.paypal.com/webapps/developer/docs/api/overview&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Scott Wiersdorf &lt;scott@perlcode.org&gt;</li> <li>Danny Hembree &lt;danny@dynamical.org&gt;</li> <li>Bradley M. Kuhn &lt;bkuhn@ebb.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006-2017 by Scott Wiersdorf, Danny Hembree, Bradley M. Kuhn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
