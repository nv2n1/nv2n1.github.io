---
title: "HTTP::OAI::Identify(3)"
name: "http-oai-identify"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-identify/"
description: "HTTP::OAI::Identify – Provide access to an OAI Identify response"
---

<p>HTTP::OAI::Identify – Provide access to an OAI Identify response</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI::Identify;
        my $i = new HTTP::OAI::Identify(
                adminEmail=&gt;'billg@microsoft.com',
                baseURL=&gt;'http://www.myarchives.org/oai',
                repositoryName=&gt;'www.myarchives.org'
        );
        for( $i-&gt;adminEmail ) {
                print $_, "\n";
        }</code></pre><h2>METHODS</h2>
<dl> 
<dt>$i = new HTTP::OAI::Identify(-baseURL=&gt;'http://arXiv.org/oai1'[, adminEmail=&gt;$email, protocolVersion=&gt;'2.0', repositoryName=&gt;'myarchive'])</dt> 
<dd>This constructor method returns a new instance of the OAI::Identify module.</dd> 
<dt>$i-&gt;version</dt> 
<dd>Return the original version of the OAI response, according to the given XML namespace.</dd> 
<dt>$i-&gt;headers</dt> 
<dd>Returns an HTTP::Headers object. Use $headers-&gt;header('headername') to retrieve field values.</dd> 
<dt>$burl = $i-&gt;baseURL([$burl])</dt> 
 
<dt>$eds = $i-&gt;earliestDatestamp([$eds])</dt> 
 
<dt>$gran = $i-&gt;granularity([$gran])</dt> 
 
<dt>$version = $i-&gt;protocolVersion($version)</dt> 
 
<dt>$name = $i-&gt;repositoryName($name)</dt> 
<dd>Returns and optionally sets the relevant header. NOTE: protocolVersion will always be '2.0'. Use $i-&gt;version to find out the protocol version used by the repository.</dd> 
<dt>@addys = $i-&gt;adminEmail([$email])</dt> 
 
<dt>@cmps = $i-&gt;compression([$cmp])</dt> 
<dd>Returns and optionally adds to the multi-value headers.</dd> 
<dt>@dl = $i-&gt;description([$d])</dt> 
<dd>Returns the description list and optionally appends a new description $d. Returns an array ref of HTTP::OAI::Descriptions, or an empty ref if there are no description.</dd> 
<dt>$d = $i-&gt;next</dt> 
<dd>Returns the next description or undef if no more description left.</dd> 
<dt>$dom = $i-&gt;toDOM</dt> 
<dd>Returns a XML::DOM object representing the Identify response.</dd>
</dl>
