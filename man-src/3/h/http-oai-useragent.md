---
title: "HTTP::OAI::UserAgent(3)"
name: "http-oai-useragent"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-useragent/"
description: "HTTP::OAI::UserAgent – Extension of the LWP::UserAgent for OAI HTTP requests"
---

<p>HTTP::OAI::UserAgent – Extension of the LWP::UserAgent for OAI HTTP requests</p> <h2>DESCRIPTION</h2>
<p>This module provides a simplified mechanism for making requests to an OAI repository, using the existing LWP::UserAgent module.</p> <h2>SYNOPSIS</h2>
<pre><code>        require HTTP::OAI::UserAgent;
        my $ua = new HTTP::OAI::UserAgent;
        my $response = $ua-&gt;request(
                baseURL=&gt;'http://arXiv.org/oai1',
                verb=&gt;'ListRecords',
                from=&gt;'2001-08-01',
                until=&gt;'2001-08-31'
        );
        print $response-&gt;content;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$ua = new HTTP::OAI::UserAgent(proxy=&gt;'www-cache',...)</dt> 
<dd>This constructor method returns a new instance of a HTTP::OAI::UserAgent module. All arguments are passed to the LWP::UserAgent constructor.</dd> 
<dt>$r = $ua-&gt;request($req)</dt> 
<dd>Requests the HTTP response defined by $req, which is a HTTP::Request object.</dd> 
<dt>$r = $ua-&gt;request(baseURL=&gt;$baseref, verb=&gt;$verb, %opts)</dt> 
<dd>Makes an HTTP request to the given OAI server (baseURL) with OAI arguments. Returns an HTTP::Response object. <p>OAI-PMH related options:</p>  <pre>        from =&gt; $from
        until =&gt; $until
        resumptionToken =&gt; $token
        metadataPrefix =&gt; $mdp
        set =&gt; $set
    </pre> </dd> 
<dt>$time_d = $ua-&gt;delay( $time_d )</dt> 
<dd>Return and optionally set a time (in seconds) to wait between requests. $time_d may be a CODEREF.</dd>
</dl>
