---

title: "avahi-browse-domains(1)"
name: "avahi-browse-domains"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avahi-browse-domains/"
description: "avahi-browse – Browse for mDNS/DNS-SD services using the Avahi daemon"
---

<p>avahi-browse – Browse for mDNS/DNS-SD services using the Avahi daemon</p> <h2>SYNOPSIS</h2>
<p>avahi-browse [options] service-type</p><p>avahi-browse [options] --all</p><p>avahi-browse [options] --browse-domains</p><p>avahi-browse [options] --dump-db</p><p>avahi-browse-domains [options]</p><h2>DESCRIPTION</h2>
<p>Browse for mDNS/DNS-SD network services and browsing domains using the Avahi daemon.</p> <h2>OPTIONS</h2>
<p>Specify a DNS-SD service type (e.g. _http._tcp) to browse for on the command line, or <b>-a</b> to browse for all available service types. Items that appear on the network are prefixed with &quot;+&quot;, items that disappear are prefixed with &quot;-&quot;. If <b>--resolve</b> is passed items that are resolved are prefixed with &quot;=&quot;.</p>
<dl> 
<dt><b>-a | --all</b></dt> 
<dd>Browse for all service types registered on the LAN, not just the one specified on the command line.</dd> 
<dt><b>-D | --browse-domains</b></dt> 
<dd>Browse for browsing domains instead for services. avahi-browse-domains is equivalent to avahi-browse --browse-domains</dd> 
<dt><b>-d | --domain=</b> <i>DOMAIN</i></dt> 
<dd>Browse in the specified domain. If omitted avahi-browse will browse in the default browsing domain (usually: local)</dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-t | --terminate</b></dt> 
<dd>Terminate after dumping a more or less complete list.</dd> 
<dt><b>-c | --cache</b></dt> 
<dd>Terminate after dumping all entries available in the cache.</dd> 
<dt><b>-l | --ignore-local</b></dt> 
<dd>Ignore local services, show only remote services.</dd> 
<dt><b>-r | --resolve</b></dt> 
<dd>Automatically resolve services found.</dd> 
<dt><b>-f | --no-fail</b></dt> 
<dd>Don't fail if the daemon is not found running. Instead, wait until it appears. If it disconnects, try to reconnect.</dd> 
<dt><b>-p | --parsable</b></dt> 
<dd>Make output easily parsable for usage in scripts. If enabled fields are separated by semicolons (;), service names are escaped. It is recommended to combine this with <b>--no-db-lookup</b>.</dd> 
<dt><b>-k | --no-db-lookup</b></dt> 
<dd>Don't lookup services types in service type database.</dd> 
<dt><b>-b | --dump-db</b></dt> 
<dd>Dump the service type database (may be combined with -k)</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-V | --version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-avahi-publish/">avahi-publish</a>(1)</b>, <b><a href="/docs/linux/man/1-avahi-resolve/">avahi-resolve</a>(1)</b>, <b><a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8)</b></p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
