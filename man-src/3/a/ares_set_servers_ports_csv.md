---
title: "ares_set_servers_ports_csv(3)"
name: "ares_set_servers_ports_csv"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_servers_ports_csv/"
description: "ares_set_servers_csv, ares_set_servers_ports_csv, ares_get_servers_csv – Set or Get a list of DNS servers used for queries."
---

<p>ares_set_servers_csv, ares_set_servers_ports_csv, ares_get_servers_csv – Set or Get a list of DNS servers used for queries.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_set_servers_csv(ares_channel_t *channel, const char* servers)
int ares_set_servers_ports_csv(ares_channel_t *channel, const char* servers)
char *ares_get_servers_csv(const ares_channel_t *channel)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_set_servers_csv</b> and <b>ares_set_servers_ports_csv</b> functions set the list of DNS servers that c-ares will query. As of v1.22.0 this function can be called on an active channel with running queries, previously it would return ARES_ENOTIMP.</p>
<p>Though not recommended, passing NULL for servers will clear all configured servers and make an inoperable channel, this may be advantageous for test simulation but unlikely to be useful in production.</p>
<p>The <b>ares_get_servers_csv</b> retrieves the list of servers in comma delimited format.</p>
<p>The input and output format is a comma separated list of servers. Two formats are available, the typical <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a>(5)</b> <i>nameserver</i> format, as well as a <i>URI</i> format. Both formats can be used at the same time in the provided CSV string.</p>
<p>The <i>nameserver</i> format is:</p>
<pre>ip[:port][%iface]
</pre>
<p>The <b>ip</b> may be encapsulated in square brackets ([ ]), and must be if using ipv6 and also specifying a port.</p><p>The <b>port</b> is optional, and will default to 53 or the value specified in <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b>.</p>
<p>The <b>iface</b> is specific to IPv6 link-local servers (fe80::/10) and should not otherwise be used.</p> <p><i>nameserver</i> format examples:</p>
<pre>192.168.1.100
192.168.1.101:53
[1:2:3::4]:53
[fe80::1]:53%eth0
</pre>
<p>The <i>URI</i> format is is made up of these defined schemes:</p>
<p><i>dns://</i> - Normal DNS server (UDP + TCP). We need to be careful not to conflict with query params defined in RFC4501 since we'd technically be extending this URI scheme. Port defaults to 53.</p><p><i>dns+tls://</i> - DNS over TLS. Port defaults to 853.</p>
<p><i>dns+https://</i> - DNS over HTTPS. Port defaults to 443.</p> 
<p>Query parameters are defined as below. Additional parameters may be defined in the future.</p>

<p><i>tcpport</i> - TCP port to use, only for <i>dns://</i> scheme. The port specified as part of the authority component of the URI will be used for both UDP and TCP by default, this option will override the TCP port.</p><p><i>ipaddr</i> - Only for <i>dns+tls://</i> and <i>dns+https://</i>. If the authority component of the URI contains a hostname, this is used to specify the ip address of the hostname. If not specified, will need to use a non-secure server to perform a DNS lookup to retrieve this information. It is always recommended to have both the ip address and fully qualified domain name specified.</p>
<p><i>hostname</i> - Only for <i>dns+tls://</i> and <i>dns+https://</i>. If the authority component of the URI contains an ip address, this is used to specify the fully qualified domain name of the server. If not specified, will need to use a non-secure server to perform a DNS reverse lookup to retrieve this information. It is always recommended to have both the ip address and fully qualified domain name specified.</p>
<p><i>domain</i> - If specified, this server is a domain-specific server. Any queries for this domain will be routed to this server. Multiple servers may be tagged with the same domain.</p> <p><i>URI</i> format Examples:</p>
<pre>dns://8.8.8.8
dns://[2001:4860:4860::8888]
dns://[fe80::b542:84df:1719:65e3%en0]
dns://192.168.1.1:55
dns://192.168.1.1?tcpport=1153
dns://10.0.1.1?domain=myvpn.com
dns+tls://8.8.8.8?hostname=dns.google
dns+tls://one.one.one.one?ipaddr=1.1.1.1
</pre>
<p><b>NOTE</b>: While we are defining the scheme for things like domain-specific servers, DNS over TLS and DNS over HTTPS, the underlying implementations for those features do not yet exist and therefore will result in errors if they are attempted to be used.</p>

<p>As of c-ares 1.24.0, <b>ares_set_servers_csv</b> and <b>ares_set_servers_ports_csv</b> are identical. Prior versions would simply omit ports in <b>ares_set_servers_csv</b> but due to the addition of link local interface support, this difference was removed.</p>
 <h2>EXAMPLE</h2>
<pre>192.168.1.100,[fe80::1]:53%eth0,dns://192.168.1.1?tcpport=1153</pre>
 <h2>RETURN VALUES</h2>
<p><b>ares_set_servers_csv(3)</b> and <b>ares_set_servers_ports_csv(3)</b> may return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The name servers configuration was successfully initialized.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The process's available memory was exhausted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The channel data identified by <i>channel</i> was invalid.</dd> 
<dt><b>ARES_ENOTINITIALIZED</b></dt> 
<dd>c-ares library initialization not yet performed.</dd>
</dl>
<p><b>ares_get_servers_csv(3)</b> returns a string representing the servers configured which must be freed with <b><a href="/docs/linux/man/3-ares_free_string/">ares_free_string</a>(3)</b>. If it returns NULL, this is an out of memory condition.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a></b>(3)</p> <h2>AVAILABILITY</h2>
<p><b>ares_set_servers_csv</b> was added in c-ares 1.7.2 <b>ares_set_servers_ports_csv</b> was added in c-ares 1.11.0. <b>ares_get_servers_csv</b> was added in c-ares 1.24.0. <i>URI</i> support was added in c-ares 1.34.0.</p>
