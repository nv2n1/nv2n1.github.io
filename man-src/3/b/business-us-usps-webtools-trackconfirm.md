---
title: "Business::US::USPS::WebTools::TrackConfirm(3)"
name: "business-us-usps-webtools-trackconfirm"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-us-usps-webtools-trackconfirm/"
description: "Business::US::USPS::WebTools::TrackConfirm – track a shipment using the USPS Web Tools"
---

<p>Business::US::USPS::WebTools::TrackConfirm – track a shipment using the USPS Web Tools</p> <h2>SYNOPSIS</h2>
<pre><code>        use Business::US::USPS::WebTools::TrackConfirm;
        my $tracker = Business::US::USPS::WebTools::TrackConfirm-&gt;new( {
                UserID   =&gt; $ENV{USPS_WEBTOOLS_USERID},
                Password =&gt; $ENV{USPS_WEBTOOLS_PASSWORD},
                Testing  =&gt; 1,
                } );
        my $array_of_hashes = $tracker-&gt;track( TrackID =&gt; $tracking_number );
        if( $tracker-&gt;is_error ) {
                warn "Oh No! $tracker-&gt;{error}{description}\n";
                }
        else {
                foreach my $hash ( reverse $hash-&gt;{TrackDetail}-&gt;@* ) {
                        say '-' x 50;
                        say join "\n", map { "$_: $hash-&gt;{$_}" }
                                qw(Event EventCity EventDate EventTime);
                        }
                }</code></pre><h2>DESCRIPTION</h2>
<p>*** THIS IS ALPHA SOFTWARE ***</p>
<p>This module implements the Track &amp; Confirm web service from the US Postal Service. It is a subclass of Business::US::USPS::WebTools.</p>
<dl> 
<dt>track( TrackID =&gt; VALUE )</dt> 
<dd>Although the USPS API allows to make multiple queries in a single request, this method one queries only one. <p>The &quot;track&quot; method takes the following keys, which come directly from the USPS web service interface:</p>  <pre>        TrackID   The tracking number
    </pre> <p>It returns an anonymous array of hashes with the data from the response. Each hash represents one step in the tracking and is blessed into Hash::AsObject. The array is in reverse chronological order (so the oldest detail is the last element). The first element is the latest status (and is mostly the same as TrackSummary from the API).</p> <p>If you want to see if something went wrong, check:</p>  <pre>        $tracker-&gt;is_error;
    </pre> <p>See the &quot;is_error&quot; documentation in Business::US::USPS::WebTools for more details on error information.</p> </dd> 
<dt>tracking_number_regex</dt> 
<dd>Returns the regex that checks a tracking number. I have it in its own method so you can easily override it if I got it wrong. <p>The USPS shows the valid forms at</p>  <pre>        https://tools.usps.com/go/TrackConfirmAction!input.action
        USPS Tracking®                        9400 1000 0000 0000 0000 00
        Priority Mail®                        9205 5000 0000 0000 0000 00
        Certified Mail®                       9407 3000 0000 0000 0000 00
        Collect on Delivery                       9303 3000 0000 0000 0000 00
        Global Express Guaranteed®                82 000 000 00
        Priority Mail Express International™  EC 000 000 000 US
        Priority Mail Express™                9270 1000 0000 0000 0000 00
                                          EA 000 000 000 US
        Priority Mail International®          CP 000 000 000 US
        Registered Mail™                      9208 8000 0000 0000 0000 00
        Signature Confirmation™               9202 1000 0000 0000 0000 00
    </pre> </dd> 
<dt>is_valid_tracking_number( ID )</dt> 
<dd>Returns a normalized version of the tracking number if ID looks like a tracking number, based on the regex from &quot;tracking_number_regex&quot;. Returns false otherwise. <p>Normalizing ID merely removes all whitespace. Sometimes the USPS shows the numbers with whitespace.</p> </dd> 
<dt>service_type( ID )</dt> 
<dd>Returns the service type, based on the examples shown by the USPS and shown in &quot;tracking_number_regex&quot;. I know this is wrong because I have tracking numbers that don't have the same leading characters for Priority Mail International.  <pre>        &lt;TrackSummary&gt;
        &lt;EventTime&gt;8:34 pm&lt;/EventTime&gt;
        &lt;EventDate&gt;September 25, 2018&lt;/EventDate&gt;
        &lt;Event&gt;Departed&lt;/Event&gt;
        &lt;EventCity&gt;NEWARK&lt;/EventCity&gt;
        &lt;EventState /&gt;&lt;EventZIPCode /&gt;
        &lt;EventCountry&gt;UNITED STATES&lt;/EventCountry&gt;
        &lt;FirmName /&gt;
        &lt;Name /&gt;
        &lt;AuthorizedAgent&gt;false&lt;/AuthorizedAgent&gt;
        &lt;EventCode&gt;AT&lt;/EventCode&gt;
        &lt;/TrackSummary&gt;&quot;
    </pre> </dd> 
<dt>test_server_host</dt> 
<dd>The testing API uses stg-production.shippingapis.com instead of the usual testing server.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>Business::US::USPS::WebTools</p>
<p>The WebTools API is documented on the US Postal Service's website:</p>

<pre>        https://www.usps.com/business/web-tools-apis/track-and-confirm-api.htm
</pre> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in GitHub:</p>

<pre>        https://github.com/ssimms/business-us-usps-webtools
</pre> <h2>AUTHOR</h2>
<p>brian d foy</p> <h2>MAINTAINER</h2>
<p>Steve Simms</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2020, Steve Simms. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
