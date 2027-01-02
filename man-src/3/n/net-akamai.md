---
title: "Net::Akamai(3)"
name: "net-akamai"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-akamai/"
description: "Net::Akamai – Utility to interface with Akamai's API"
---

<p>Net::Akamai – Utility to interface with Akamai's API</p> <h2>SYNOPSIS</h2>
<pre><code> my $data = new Net::Akamai::RequestData(
        email=&gt;'my@email.com', 
        user =&gt; 'myuser', 
        pwd =&gt; 'mypass'
 );
 $data-&gt;add_url('http://www.myurl.com');
 $data-&gt;add_url('http://www.myurl.com/somethingelse');
 my $ap = new Net::Akamai(req_data=&gt;$data);
 my $res = $ap-&gt;purge;
 
 if (!$res-&gt;accepted) {
        die "$res";
 }
 elsif ($res-&gt;warning) {
        warn "$res";
 }</code></pre><h2>DESCRIPTION</h2>
<p>Handles akamai purge request of multiple URLs</p>
<p>Patches welcome for extra functionality</p> <h2>Attributes</h2> <h3>soap_version</h3>
<p>SOAP::Lite version</p> <h3>proxy</h3>
<p>akamai purge proxy</p> <h3>uri</h3>
<p>akamai purge uri</p> <h3>soap</h3>
<p>SOAP::Lite object</p> <h3>req_data</h3>
<p>Net::Akamai::RequestData object to hold data associated with an akamai request</p> <h3>res_data</h3>
<p>Net::Akamai::ResponseData object holds data associated with an akamai response</p> <h2>Methods</h2> <h3>purge</h3>
<p>initiate the purge request</p> <h2>TODO</h2>
<dl> 
<dt>more tests and doc</dt> 
 
<dt>support to read urls from file</dt> 
 
<dt>better error checking and failure reporting</dt> 

</dl> <h2>AUTHOR</h2>
<p>John Goulah &lt;jgoulah@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Aran Deltac &lt;bluefeet@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
