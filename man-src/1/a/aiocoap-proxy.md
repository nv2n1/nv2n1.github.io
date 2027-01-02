---
title: "aiocoap-proxy(1)"
name: "aiocoap-proxy"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aiocoap-proxy/"
description: "aiocoap-proxy – forward and reverse proxy server for CoAP"
---

<p>aiocoap-proxy – forward and reverse proxy server for CoAP</p>
<p>a plain CoAP proxy that can work both as forward and as reverse proxy</p>
 
<pre>usage: aiocoap-proxy [-h] [--version] [--forward] [--reverse] [--bind BIND]
                     [--credentials CREDENTIALS]
                     [--tls-server-certificate CRT] [--tls-server-key KEY]
                     [--register [RD-URI]] [--register-as EP[.D]]
                     [--register-proxy] [--namebased NAME:DEST]
                     [--subdomainbased NAME:DEST] [--pathbased PATH:DEST]
                     [--unconditional DEST]
</pre>
<h2>NAMED ARGUMENTS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl><h2>MODE</h2>
<p>Required argument for setting the operation mode</p> <dl> 
<dt><b>--forward</b></dt> 
<dd>Run as forward proxy <p>Default: <b>False</b></p> </dd> 
<dt><b>--reverse</b></dt> 
<dd>Run as reverse proxy <p>Default: <b>False</b></p> </dd>
</dl><h2>DETAILS</h2>
<p>Options that govern how requests go in and out</p> <dl> 
<dt><b>--bind</b></dt> 
<dd>Host and/or port to bind to (see --help-bind for details)</dd> 
<dt><b>--credentials</b></dt> 
<dd>JSON file pointing to credentials for the server's identity/ies.</dd> 
<dt><b>--tls-server-certificate</b></dt> 
<dd>TLS certificate (chain) to present to connecting clients (in PEM format)</dd> 
<dt><b>--tls-server-key</b></dt> 
<dd>TLS key to load that supports the server certificate</dd> 
<dt><b>--register</b></dt> 
<dd>Register with a Resource directory <p>Default: <b>False</b></p> </dd> 
<dt><b>--register-as</b></dt> 
<dd>Endpoint name (with possibly a domain after a dot) to register as</dd> 
<dt><b>--register-proxy</b></dt> 
<dd>Ask the RD to serve as a reverse proxy. Note that this is only practical for --unconditional or --pathbased reverse proxies. <p>Default: <b>False</b></p> </dd>
</dl><h2>RULES</h2>
<p>Sequence of forwarding rules that, if matched by a request, specify a forwarding destination. Destinations can be prefixed to change their behavior: With an '@' sign, they are treated as forward proxies. With a '!' sign, the destination is set as Uri-Host.</p> <dl> 
<dt><b>--namebased</b></dt> 
<dd>If Uri-Host matches NAME, route to DEST</dd> 
<dt><b>--subdomainbased</b></dt> 
<dd>If Uri-Host is anything.NAME, route to DEST</dd> 
<dt><b>--pathbased</b></dt> 
<dd>If a requested path starts with PATH, split that part off and route to DEST</dd> 
<dt><b>--unconditional</b></dt> 
<dd>Route all requests not previously matched to DEST</dd>
</dl><h2>Copyright</h2>
<p>Christian Amsüss and the aiocoap contributors</p>
