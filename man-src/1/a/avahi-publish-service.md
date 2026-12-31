---

title: "avahi-publish-service(1)"
name: "avahi-publish-service"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avahi-publish-service/"
description: "avahi-publish-service – Register an mDNS/DNS-SD service or host name or address mapping using the Avahi daemon"
---

<p>avahi-publish-service – Register an mDNS/DNS-SD service or host name or address mapping using the Avahi daemon</p> <h2>SYNOPSIS</h2>
<p>avahi-publish -s [options] name service-type port [TXT data ...]</p><p>avahi-publish-service [options] name service-type port [TXT data ...]</p><p>avahi-publish -a [options] host name address</p><p>avahi-publish-address [options] host name address</p><h2>DESCRIPTION</h2>
<p>Register an mDNS/DNS-SD service or host name/address mapping using the Avahi daemon.</p> <h2>OPTIONS</h2>
<p>When calling in service registration mode, specify a DNS-SD service name (e.g. &quot;Lennart's Files&quot;), a service type (e.g. _http._tcp) and an IP port number for the service, optionally followed by any number of TXT record strings on the command line. When calling in address/host name registration mode specify a fully qualified host name and an address (IPv4 or IPv6).</p>
<dl> 
<dt><b>-s | --service</b></dt> 
<dd>Register a service. avahi-publish-service is equivalent to avahi-publish -s.</dd> 
<dt><b>-a | --address</b></dt> 
<dd>Register an address/host name mapping. avahi-publish-address is equivalent to avahi-publish -a.</dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-H | --host=</b> <i>HOSTNAME</i></dt> 
<dd>Specify a host name for this service, in case it doesn't reside on the local host. This host name needs to be fully qualified and resolvable using mDNS or unicast DNS.</dd> 
<dt><b>-d | --domain=</b> <i>DOMAIN</i></dt> 
<dd>Publish the service in the specified domain. If omitted the Avahi daemon will publish it in its default domain (usually .local).</dd> 
<dt><b>--subtype=</b> <i>SUBTYPE</i></dt> 
<dd>Register the service with an additional subtype in addition to the main type. DNS-SD subtypes have the form _anon._sub._ftp._tcp, where _anon is the identifier of the subtype and _ftp._tcp is the main type. You may pass this option multiple times to register the service with multiple subtypes.</dd> 
<dt><b>-f | --no-fail</b></dt> 
<dd>Don't fail if the daemon is not found running. Instead, wait until it appears. If it disconnects, try to reconnect.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help</dd> 
<dt><b>-V | --version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-avahi-resolve/">avahi-resolve</a>(1)</b>, <b><a href="/docs/linux/man/1-avahi-browse/">avahi-browse</a>(1)</b>, <b><a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8)</b></p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
