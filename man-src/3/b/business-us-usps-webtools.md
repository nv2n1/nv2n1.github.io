---
title: "Business::US::USPS::WebTools(3)"
name: "business-us-usps-webtools"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-us-usps-webtools/"
description: "Business::US::USPS::WebTools – Use the US Postal Service Web Tools"
---

<p>Business::US::USPS::WebTools – Use the US Postal Service Web Tools</p> <h2>SYNOPSIS</h2>
<pre><code>        use Business::US::USPS::WebTools;
        # see subclasses for API details</code></pre><h2>DESCRIPTION</h2>
<p>*** THIS IS ALPHA SOFTWARE ***</p>
<p>This is the base class for the WebTools web service from the US Postal Service. The USPS offers several services, and this module handles the parts common to all of them: making the request, getting the response, parsing error reponses, and so on. The interesting stuff happens in one of the subclasses which implement a particular service. So far, the only subclass in this distribution is &quot;Business::US::USPS::WebTools::AddressStandardization&quot;.</p>
<dl> 
<dt>new( ANONYMOUS_HASH )</dt> 
<dd>Make the web service object. Pass is an anonymous hash with these keys:  <pre>        UserID          the user id provided by the USPS
        Password        the password provided by the USPS
        Testing         true or false, to select the right server
    </pre> <p>If you don't pass the UserID or Password entries, &quot;new&quot; looks in the environment variables USPS_WEBTOOLS_USERID and USPS_WEBTOOLS_PASSWORD.</p> <p>If &quot;new&quot; cannot find both the User ID and the Password, it croaks.</p> <p>If you pass a true value with the Testing key, the object will use the testing server host name and the testing URL path. If the Testing key is false or not present, the object uses the live server details.</p> </dd> 
<dt>userid</dt> 
<dd>Returns the User ID for the web service. You need to get this from the US Postal Service.</dd> 
<dt>password</dt> 
<dd>Returns the Password for the web service. You need to get this from the US Postal Service.</dd> 
<dt>url</dt> 
<dd>Returns the URL for the request to the web service. So far, all requests are GET request with all of the data in the query string.</dd> 
<dt>tx</dt> 
<dd>Returns the transaction from the Mojo::UserAgent request.</dd> 
<dt>response</dt> 
<dd>Returns the response from the web service. This is the slightly modified response. So far it only fixes up line endings and normalizes some error output for inconsistent responses from different physical servers.</dd> 
<dt>is_error</dt> 
<dd>Returns true if the response to the last request was an error, and false otherwise. <p>If the response was an error, this method sets various fields in the object:</p>  <pre>        $self-&gt;{error}{number}
        $self-&gt;{error}{source}
        $self-&gt;{error}{description}
        $self-&gt;{error}{help_file}
        $self-&gt;{error}{help_context}
    </pre> </dd> 
<dt>live_server_host</dt> 
<dd>This is production.shippingapis.com. The modules choose this host when you have not set &quot;Testing&quot; to a true value.</dd> 
<dt>test_server_host</dt> 
<dd>For most APIs, this is testing.shippingapis.com. The modules choose this host when you have set &quot;Testing&quot; to a true value.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The WebTools API is documented on the US Postal Service's website:</p>

<pre>        http://www.usps.com/webtools/htm/Address-Information.htm
</pre> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in GitHub:</p>

<pre>        https://github.com/ssimms/business-us-usps-webtools
</pre> <h2>AUTHOR</h2>
<p>brian d foy</p> <h2>MAINTAINER</h2>
<p>Steve Simms</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2020, Steve Simms. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
