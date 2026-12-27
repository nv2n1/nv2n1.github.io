---
title: "vcl-backend(7)"
name: "vcl-backend"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vcl-backend/"
description: "VCL-backends – Configuring Backends"
---

<p>VCL-backends - Configuring Backends</p> <h2>Backend definition</h2>
<p>A backend declaration creates and initialises a named backend object. A declaration start with the keyword <b>backend</b> followed by the name of the backend. The actual declaration is in curly brackets, in a key/value fashion.:</p> 
<pre>backend name {
    .attribute1 = value;
    .attribute2 = value;
    [...]
}
</pre>
<p>If there is a backend named <b>default</b> it will be used unless another backend is explicitly set. If no backend is named <b>default</b> the first backend in the VCL program becomes the default.</p>
<p>If you only use dynamic backends created by VMODs, an empty, always failing (503) backend can be specified:</p> 
<pre>backend default none;
</pre>
<p>A backend must be specified with either a <b>.host</b> or a <b>.path</b> attribute, but not both. All other attributes have default values.</p> <h2>Attribute .host</h2>
<p>To specify a networked backend <b>.host</b> takes either a numeric IPv4/IPv6 address or a domain name which resolves to <i>at most</i> one IPv4 and one IPv6 address:</p> 
<pre>.host = &quot;127.0.0.1&quot;;
.host = &quot;[::1]:8080&quot;;
.host = &quot;example.com:8081&quot;;
.host = &quot;example.com:http&quot;;
</pre>
<h2>Attribute .port</h2>
<p>The TCP port number or service name can be specified as part of <b>.host</b> as above or separately using the <b>.port</b> attribute:</p> 
<pre>.port = &quot;8081&quot;;
.port = &quot;http&quot;;
</pre>
<h2>Attribute .path</h2>
<p>The absolute path to a Unix(4) domain socket of a local backend:</p> 
<pre>.path = &quot;/var/run/http.sock&quot;;
</pre>
<p>or, where available, <b>@</b> followed by the name of an abstract socket of a local backend:</p> 
<pre>.path = &quot;@mybackend&quot;;
</pre>
<p>A warning will be issued if the uds-socket does not exist when the VCL is loaded. This makes it possible to start the UDS-listening peer, or set the socket file's permissions afterwards.</p>
<p>If the uds-socket socket does not exist or permissions deny access, connection attempts will fail.</p> <h2>Attribute .host_header</h2>
<p>A host header to add to probes and regular backend requests if they have no such header:</p> 
<pre>.host_header = &quot;example.com&quot;;
</pre>
<h2>Timeout Attributes</h2>
<p>These attributes control how patient <i>varnishd</i> is during backend fetches:</p> 
<pre>.connect_timeout = 1.4s;
.first_byte_timeout = 20s;
.between_bytes_timeout = 10s;
</pre>
<p>The default values comes parameters with the same names, see <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i>.</p> <h2>Attribute .max_connections</h2>
<p>Limit how many simultaneous connections varnish can open to the backend:</p> 
<pre>.max_connections = 1000;
</pre>
<h2>Attribute .wait_limit</h2>
<p>Maximum number of transactions that can queue waiting for a backend connection to become available:</p> 
<pre>.wait_limit = 1000;
</pre>
<p>Note that this feature must be used with caution, as it can cause threads to pile up and increase response times.</p>
<p>Defaults to the <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <i>backend_wait_limit</i> parameter.</p> <h2>Attribute .wait_timeout</h2>
<p>When a transaction is queued waiting for a backend connection to become available (see <i>.wait_limit</i>), this is the time that the transaction will wait before giving up:</p> 
<pre>.wait_timeout = 1s;
</pre>
<p>It is strongly advised to never set this higher than a couple of seconds.</p>
<p>Defaults to the <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <i>backend_wait_timeout</i> parameter.</p> <h2>Attribute .proxy_header</h2>
<p>Send a PROXY protocol header to the backend with the <b>client.ip</b> and <b>server.ip</b> values:</p> 
<pre>.proxy_header = 2;
</pre>
<p>Legal values are one and two, depending which version of the PROXY protocol you want.</p>
<p><i>Notice</i> this setting will lead to backend connections being used for a single request only (subject to future improvements). Thus, extra care should be taken to avoid running into failing backend connections with EADDRNOTAVAIL due to no local ports being available. Possible options are:</p> <ul> <li>Use additional backend connections to extra IP addresses or TCP ports</li> <li>Increase the number of available ports (Linux sysctl <b>net.ipv4.ip_local_port_range</b>)</li> <li>Reuse backend connection ports early (Linux sysctl <b>net.ipv4.tcp_tw_reuse</b>)</li>
</ul>
<h2>Attribute .preamble</h2>
<p>Send a BLOB on all newly opened connections to the backend:</p> 
<pre>.preamble = :SGVsbG8gV29ybGRcbgo=:;
</pre>
<h2>Attribute .via</h2>
<p>Name of another <i>proxy</i> backend through which to make the connection to the <i>destination</i> backend using the PROXY2 &lt;https://raw.githubusercontent.com/haproxy/haproxy/master/doc/proxy-protocol.txt&gt; protocol, for example:</p> 
<pre>backend proxy {
  .path = &quot;/path/to/proxy2_endpoint&quot;;
}
backend destination {
  .host = &quot;1.2.3.4&quot;;
  .via = proxy;
}
</pre>
<p>The <i>proxy</i> backend can also use a <b>.host</b>/<b>.port</b> definition rather than <b>.path</b>.</p>
<p>Use of the <b>.path</b> attribute for the <i>destination</i> backend is not supported.</p>
<p>The <b>.via</b> attribute is unrelated to <b>.proxy_header</b>. If both are used, a second header is sent as per <b>.proxy_header</b> specification.</p>
<p>Unless specified for <i>destination</i>, the <b>connect_timeout</b>, <b>first_byte_timeout</b> and <b>between_bytes_timeout</b> attributes are copied from <i>proxy</i> to <i>destination</i>.</p>
<p>As of this release, the <i>proxy</i> backend used with <b>.via</b> cannot be a director, it cannot itself use <b>.via</b> (error: <i>Cannot stack .via</i> <i>backends</i>) and the protocol is fixed to PROXY2 &lt;https://raw.githubusercontent.com/haproxy/haproxy/master/doc/proxy-protocol.txt&gt;.</p>
<p>Implementation detail:</p>
<p>If <b>.via = &lt;proxy&gt;</b> is used, a PROXY2 &lt;https://raw.githubusercontent.com/haproxy/haproxy/master/doc/proxy-protocol.txt&gt; preamble is created with the <i>destination</i> backend's address information as <b>dst_addr</b>/<b>dst_port</b> and, optionally, other TLV attributes. The connection is then made to the <i>proxy</i> backend's endpoint (<b>path</b> or <b>host</b>/<b>port</b>). This is technically equivalent to specifying a <b>backend</b> <b>destination_via_proxy</b> with a <b>.preamble</b> attribute containing the appropriate PROXY2 &lt;https://raw.githubusercontent.com/haproxy/haproxy/master/doc/proxy-protocol.txt&gt; preamble for the <i>destination</i> backend.</p> <h2>Attribute .authority</h2>
<p>The HTTP authority to use when connecting to this backend. If unset, <b>.host_header</b> or <b>.host</b> are used.</p>
<p><b>.authority = &quot;&quot;</b> disables sending an authority.</p>
<p><b>.authority</b> can not be an IP address.</p>
<p>A colon and anything following (signifying a port) is removed from the authority.</p>
<p>As of this release, the attribute is only used by <b>.via</b> connections as a <b>PP2_TYPE_AUTHORITY</b> Type-Length-Value (TLV) in the PROXY2 &lt;https://raw.githubusercontent.com/haproxy/haproxy/master/doc/proxy-protocol.txt&gt; preamble.</p> <h2>Attribute .probe</h2>
<p>Please see <i>vcl-probe(7)</i>.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li> <li><i>vcl-probe(7)</i></li> <li><i><a href="/docs/linux/man/3-vmod_directors/">vmod_directors</a>(3)</i></li> <li><i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i></li>
</ul><h2>HISTORY</h2>
<p>VCL was developed by Poul-Henning Kamp in cooperation with Verdens Gang AS, Redpill Linpro and Varnish Software. This manual page is written by Per Buer, Poul-Henning Kamp, Martin Blix Grydeland, Kristian Lyngstøl, Lasse Karstensen and others.</p> <h2>COPYRIGHT</h2>
<p>This document is licensed under the same license as Varnish itself. See LICENSE for details.</p> <ul> <li>Copyright (c) 2006 Verdens Gang AS</li> <li>Copyright (c) 2006-2021 Varnish Software AS</li>
</ul>
