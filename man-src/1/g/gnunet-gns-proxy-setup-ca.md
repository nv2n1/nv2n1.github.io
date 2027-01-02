---
title: "gnunet-gns-proxy-setup-ca(1)"
name: "gnunet-gns-proxy-setup-ca"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-gns-proxy-setup-ca/"
description: "gnunet-gns-proxy – run a client-side GNS SOCKS proxy"
---

<p><code>gnunet-gns-proxy</code> – run a client-side GNS SOCKS proxy</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-gns-proxy</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-a</code> <var>AUTHORITY</var> | <code>--authority=</code><var>AUTHORITY</var>] [<code>-p</code> <var>PORT</var> | <code>--port=</code><var>PORT</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Most users will want to run this SOCKS proxy. It can be used in combination with browsers that support the SOCKS 4a protocol.</p>
<p>The proxy will perform SSL authentication of GNS names and rewrite GNS enabled HTML content. To assert the validity of GNS names a local root CA certificate has to be generated that is used by the proxy. Thus &quot;gnunet-gns-proxy-setup-ca&quot; should be executed before the first launch of this proxy or the --authority switch is used to specify an appropriate CA certificate that is already trusted by the browser.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-a</code> <var>AUTHORITY</var> | <code>--authority=</code><var>AUTHORITY</var></dt> 
<dd>Path to a PEM CA file that contains the certificate and private key of the CA to use to assert the validity of GNS names. The default port is specified in the configuration file for the gns service under &quot;[gns-proxy]&quot;: &quot;[gns-proxy]&quot; PROXY_CACERT</dd> 
<dt><code>-p</code> <var>PORT</var> | <code>--port=</code><var>PORT</var></dt> 
<dd>The port this proxy should listen on. Default is 7777.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-gns(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
