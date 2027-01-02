---
title: "aiocoap-rd(1)"
name: "aiocoap-rd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aiocoap-rd/"
description: "aiocoap-rd – Resource Directory server"
---

<p>aiocoap-rd – Resource Directory server</p>
<p>A plain CoAP resource directory according to RFC9176 &lt;https://datatracker.ietf.org/doc/html/rfc9176&gt;</p>
<p>Known Caveats:</p> <ul> <li>It is very permissive. Not only is no security implemented.</li> <li>This may and will make exotic choices about discoverable paths wherever it can (see StandaloneResourceDirectory documentation)</li> <li>Split-horizon is not implemented correctly</li> <li>Unless enforced by security (ie. not so far), endpoint and sector names (ep, d) are not checked for their lengths or other validity.</li> <li>Simple registrations don't cache .well-known/core contents</li>
</ul>
 
<pre>usage: aiocoap-rd [-h] [--bind BIND] [--credentials CREDENTIALS]
                  [--tls-server-certificate CRT] [--tls-server-key KEY]
                  [--version] [--proxy-domain PROXY_DOMAIN] [--lwm2m-compat]
                  [--no-lwm2m-compat] [--verbose]
</pre>
<h2>NAMED ARGUMENTS</h2> <dl> 
<dt><b>--bind</b></dt> 
<dd>Host and/or port to bind to (see --help-bind for details)</dd> 
<dt><b>--credentials</b></dt> 
<dd>JSON file pointing to credentials for the server's identity/ies.</dd> 
<dt><b>--tls-server-certificate</b></dt> 
<dd>TLS certificate (chain) to present to connecting clients (in PEM format)</dd> 
<dt><b>--tls-server-key</b></dt> 
<dd>TLS key to load that supports the server certificate</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--proxy-domain</b></dt> 
<dd>Enable the RD proxy extension. Example: <i>proxy.example.net</i> will produce base URIs like <i>coap://node1.proxy.example.net/</i>. The names must all resolve to an address the RD is bound to.</dd> 
<dt><b>--lwm2m-compat</b></dt> 
<dd>Compatibility mode for LwM2M clients that can not perform some discovery steps (moving the registration resource to <i>/rd</i>)</dd> 
<dt><b>--no-lwm2m-compat</b></dt> 
<dd>Disable all compatibility with LwM2M clients that can not perform some discovery steps (not even accepting registrations at <i>/rd</i> with warnings) <p>Default: <b>True</b></p> </dd> 
<dt><b>--verbose</b></dt> 
<dd>Increase debug log output (repeat for increased verbosity) <p>Default: <b>0</b></p> </dd>
</dl><h2>Copyright</h2>
<p>Christian Amsüss and the aiocoap contributors</p>
