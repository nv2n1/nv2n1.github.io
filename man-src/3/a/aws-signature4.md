---
title: "AWS::Signature4(3)"
name: "aws-signature4"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aws-signature4/"
description: "AWS::Signature4 – Create a version4 signature for Amazon Web Services"
---

<p>AWS::Signature4 – Create a version4 signature for Amazon Web Services</p> <h2>SYNOPSIS</h2>
<pre><code> use AWS::Signature4;
 use HTTP::Request::Common;
 use LWP;
 my $signer = AWS::Signature4-&gt;new(-access_key =&gt; 'AKIDEXAMPLE',
                                   -secret_key =&gt; 'wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY');
 my $ua     = LWP::UserAgent-&gt;new();
 # Example POST request
 my $request = POST('https://iam.amazonaws.com',
                    [Action=&gt;'ListUsers',
                     Version=&gt;'2010-05-08']);
 $signer-&gt;sign($request);
 my $response = $ua-&gt;request($request);
 # Example GET request
 my $uri     = URI-&gt;new('https://iam.amazonaws.com');
 $uri-&gt;query_form(Action=&gt;'ListUsers',
                  Version=&gt;'2010-05-08');
 my $url = $signer-&gt;signed_url($uri); # This gives a signed URL that can be fetched by a browser
 my $response = $ua-&gt;get($url);</code></pre><h2>DESCRIPTION</h2>
<p>This module implement's Amazon Web Service's Signature version 4 (http://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).</p> <h2>METHODS</h2>
<dl> 
<dt>$signer = AWS::Signature4-&gt;new(-access_key =&gt; $account_id,-secret_key =&gt; $private_key);</dt> 
<dd>Create a signing object using your AWS account ID and secret key. You may also use the temporary security tokens received from Amazon's STS service, either by passing the access and secret keys derived from the token, or by passing a VM::EC2::Security::Token produced by the VM::EC2 module. <p>Arguments:</p>  <pre> Argument name       Argument Value
 -------------       --------------
 -access_key         An AWS access key (account ID)
 -secret_key         An AWS secret key
 -security_token     A VM::EC2::Security::Token object
    </pre> <p>If a security token is provided, it overrides any values given for -access_key or -secret_key.</p> <p>If the environment variables EC2_ACCESS_KEY and/or EC2_SECRET_KEY are set, their contents are used as defaults for -access_key and -secret_key.</p> </dd> 
<dt>$signer-&gt;sign($request [,$region] [,$payload_sha256_hex])</dt> 
<dd>Given an HTTP::Request object, add the headers required by AWS and then sign it with a version 4 signature by adding an &quot;Authorization&quot; header. <p>The request must include a URL from which the AWS endpoint and service can be derived, such as &quot;ec2.us-east-1.amazonaws.com.&quot; In some cases (e.g. S3 bucket operations) the endpoint does not indicate the region. In this case, the region can be forced by passing a defined value for $region. The current date and time will be added to the request using an &quot;X-Amz-Date header.&quot; To force the date and time to a fixed value, include the &quot;Date&quot; header in the request.</p> <p>The request content, or &quot;payload&quot; is retrieved from the HTTP::Request object by calling its <b>content()</b> method.. Under some circumstances the payload is not included directly in the request, but is in an external file that will be uploaded as the request is executed. In this case, you must pass a second argument containing the results of running <b>sha256_hex()</b> (from the Digest::SHA module) on the content.</p> <p>The method returns a true value if successful. On errors, it will throw an exception.</p> </dd> 
<dt>$url = $signer-&gt;signed_url($request)</dt> 
<dd>This method will generate a signed GET URL for the request. The URL will include everything needed to perform the request.</dd> 
<dt>my $url $signer-&gt;signed_url($request_or_uri [,$expires])</dt> 
<dd>Pass an HTTP::Request, a URI object, or just a plain URL string containing the proper endpoint and parameters needed for an AWS REST API Call. This method will return an appropriately signed request as a URI object, which can be shared with non-AWS users for the purpose of, e.g., accessing an object in a private S3 bucket. <p>Pass an optional $expires argument to indicate that the URL will only be valid for a finite period of time. The value of the argument is in seconds.</p> </dd> 
<dt>$signing_key = AWS::Signature4-&gt;signing_key($secret_access_key,$service_name,$region,$date)</dt> 
<dd>Return just the signing key in the event you wish to roll your own signature.</dd>
</dl> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2014 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
