---
title: "simple2zoom(1)"
name: "simple2zoom"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simple2zoom/"
description: "simple2zoom – generic Swiss Army Server for proxying between IR standards"
---

<p>simple2zoom – generic Swiss Army Server for proxying between IR standards</p> <h2>SYNOPSIS</h2>
<pre><code>"simple2zoom" [ "-c" configFile ] [ "--" YAZ-options ] [ listener-address ... ]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;simple2zoom&quot; provides a generic gateway between the Z39.50 and SRU/SRW Information Retrieval protocols. Because it relies on the &quot;Net::Z3950::SimpleServer&quot; and &quot;ZOOM&quot; modules for the server and client funcationality respectively, because both of these modules are based on the YAZ toolkit, and because YAZ transparently handles all three standard IR protocols (ANDI/NISO Z39.50, SRU and SRW), it can function as a gateway from any and to any of these protocols. However, its principle purpose is as a Z39.50 server that proxies requests through to a backend by acting as an SRU client.</p>
<p>The following command-line options govern how the gateway functions:</p>
<dl> 
<dt>-c configFile</dt> 
<dd>Specifies that the named <i>configFile</i> should be used to configure the functionality of the gateway: if this option is not specified, then the file &quot;client.xml&quot; is used. The format of the configuration file is described separately in &quot;Net::Z3950::Simple2ZOOM::Config&quot;, and a sample configuration file, &quot;test.xml&quot;, is supplied in the &quot;etc&quot; directory of the distribution.</dd> 
<dt>--</dt> 
<dd>Indicates the end of &quot;simple2zoom&quot;-specific options. This is required if YAZ options are to be specified, so that &quot;simple2zoom&quot; doesn't try to interpret them itself.</dd> 
<dt><i>YAZ-options</i></dt> 
<dd>Command-line arguments subsequent to the &quot;--&quot; option are interpreted by the YAZ backend server as described at http://www.indexdata.dk/yaz/doc/server.invocation.tkl <p>These options provide the means to control many aspects of the gateway's functioning: for example, whether the server forks a new process for each client or runs a single process using select(); how (if at all) to interpret incoming SRU requests; whether and how to log protocol packets for debugging.</p> </dd> 
<dt><i>listener-address</i></dt> 
<dd>One or more YAZ-style listener addresses may be specified, and the server will accept connections on those addresses: for example, @:9998, &quot;unix:/tmp/somesocket&quot; or &quot;ssl:myhost.com:210&quot;. If no explicit listener addresses are provided, the server listens on port 9999.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The &quot;Net::Z3950::Simple2ZOOM&quot; module.</p>
<p>The &quot;Net::Z3950::Simple2ZOOM::Config&quot; manual for the configuration-file format.</p>
<p>The &quot;Net::Z3950::SimpleServer&quot; module.</p>
<p>The &quot;ZOOM&quot; module (in the &quot;Net::Z3950::ZOOM&quot; distribution).</p> <h2>AUTHOR</h2>
<p>Sebastian Hammer &lt;quinn@miketaylor.org.uk&gt;</p>
<p>Mike Taylor &lt;mike@indexdata.com&gt;</p>
<p>The development of &quot;simple2zoom&quot;, and the &quot;Net::Z3950::Simple2ZOOM&quot; library that provides its functionality, has been partially sponsored by the National Library of Australia, whose contribution we gratefully acknowledge.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2007 by Index Data.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
