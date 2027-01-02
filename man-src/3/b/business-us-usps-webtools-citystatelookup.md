---
title: "Business::US::USPS::WebTools::CityStateLookup(3)"
name: "business-us-usps-webtools-citystatelookup"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-us-usps-webtools-citystatelookup/"
description: "Business::US::USPS::WebTools::CityStateLookup – lookup a City and State by Zip Code"
---

<p>Business::US::USPS::WebTools::CityStateLookup – lookup a City and State by Zip Code</p> <h2>SYNOPSIS</h2>
<pre><code>        use Business::US::USPS::WebTools::AddressStandardization;
        my $looker_upper = Business::US::USPS::WebTools::CityStateLookup-&gt;new( {
                UserID   =&gt; $ENV{USPS_WEBTOOLS_USERID},
                Password =&gt; $ENV{USPS_WEBTOOLS_PASSWORD},
                Testing  =&gt; 1,
                } );
        my $hash = $looker_upper-&gt;lookup_city_state(
                );
        if( $looker_upper-&gt;is_error )
                {
                warn "Oh No! $looker_upper-&gt;{error}{description}\n";
                }
        else
                {
                print join "\n", map { "$_: $hash-&gt;{$_}" }
                        qw(FirmName Address1 Address2 City State Zip5 Zip4);
                }</code></pre><h2>DESCRIPTION</h2>
<p>*** THIS IS ALPHA SOFTWARE ***</p>
<p>This module implements the Address Standardization web service from the US Postal Service. It is a subclass of Business::US::USPS::WebTools.</p>
<dl> 
<dt>lookup_city_state( KEY, VALUE, ... )</dt> 
<dd>The &quot;verify_address&quot; method takes the following keys, which come directly from the USPS web service interface:  <pre>        FirmName        The name of the company
        Address1        The suite or apartment
        Address2        The street address
        City            The name of the city
        State           The two letter state abbreviation
        Zip5            The 5 digit zip code
        Zip4            The 4 digit extension to the zip code
    </pre> <p>It returns an anonymous hash with the same keys, but the values are the USPS's canonicalized address. If there is an error, the hash values will be the empty string, and the error flag is set. Check is with &quot;is_error&quot;:</p>  <pre>        $verifier-&gt;is_error;
    </pre> <p>See the &quot;is_error&quot; documentation in Business::US::USPS::WebTools for more details on error information.</p> </dd>
</dl>  <h2>SEE ALSO</h2>
<p>Business::US::USPS::WebTools</p>
<p>The WebTools API is documented on the US Postal Service's website:</p>

<pre>        https://www.usps.com/business/web-tools-apis/address-information-api.pdf
</pre> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in GitHub:</p>

<pre>        https://github.com/ssimms/business-us-usps-webtools
</pre> <h2>AUTHOR</h2>
<p>brian d foy</p> <h2>MAINTAINER</h2>
<p>Steve Simms</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2020, Steve Simms. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
