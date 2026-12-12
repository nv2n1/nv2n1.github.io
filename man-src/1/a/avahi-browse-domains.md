---

title: "avahi-browse-domains(1)"
name: "avahi-browse-domains"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avahi-browse-domains/"
description: "avahi-browse – Browse for mDNS/DNS-SD services using the Avahi daemon"
---

<p> avahi-browse &#8211; Browse for mDNS/DNS-SD services using the Avahi daemon </p>
<h2>SYNOPSIS</h2>
<p> <code>avahi-browse [</code><i>options</i><code>] </code><i>service-type</i><code> </p>
<p> avahi-browse [</code><i>options</i><code>] --all </p>
<p> avahi-browse [</code><i>options</i><code>] --browse-domains </p>
<p> avahi-browse [</code><i>options</i><code>] --dump-db </p>
<p> avahi-browse-domains [</code><i>options</i><code>] </code></p>
<h2>DESCRIPTION</h2>
<p> Browse for mDNS/DNS-SD network services and browsing domains using the Avahi daemon.</p>
<h2>OPTIONS</h2>
<p> Specify a DNS-SD service type (e.g. _http._tcp) to browse for on the command line, or <code>-a</code> to browse for all available service types. Items that appear on the network are prefixed with &quot;+&quot;, items that disappear are prefixed with &quot;-&quot;. If <code>--resolve</code> is passed items that are resolved are prefixed with &quot;=&quot;.</p>
<dl>
<dt><code>-a | --all</code></dt>
<dd> Browse for all service types registered on the LAN, not just the one specified on the command line.</dd>
<dt><code>-D | --browse-domains</code></dt>
<dd> Browse for browsing domains instead for services. avahi-browse-domains is equivalent to avahi-browse &#8211;browse-domains</dd>
<dt><code>-d | --domain=</code> <i>DOMAIN</i></dt>
<dd> Browse in the specified domain. If omitted avahi-browse will browse in the default browsing domain (usually: local)</dd>
<dt><code>-v | --verbose</code></dt>
<dd> Enable verbose mode.</dd>
<dt><code>-t | --terminate</code></dt>
<dd> Terminate after dumping a more or less complete list.</dd>
<dt><code>-c | --cache</code></dt>
<dd> Terminate after dumping all entries available in the cache.</dd>
<dt><code>-l | --ignore-local</code></dt>
<dd> Ignore local services, show only remote services.</dd>
<dt><code>-r | --resolve</code></dt>
<dd> Automatically resolve services found.</dd>
<dt><code>-f | --no-fail</code></dt>
<dd> Don&#8217;t fail if the daemon is not found running. Instead, wait until it appears. If it disconnects, try to reconnect.</dd>
<dt><code>-p | --parsable</code></dt>
<dd> Make output easily parsable for usage in scripts. If enabled fields are separated by semicolons (;), service names are escaped. It is recommended to combine this with <code>--no-db-lookup</code>.</dd>
<dt><code>-k | --no-db-lookup</code></dt>
<dd> Don&#8217;t lookup services types in service type database.</dd>
<dt><code>-b | --dump-db</code></dt>
<dd> Dump the service type database (may be combined with -k)</dd>
<dt><code>-h | --help</code></dt>
<dd> Show help.</dd>
<dt><code>-V | --version</code></dt>
<dd> Show version information.</dd></dl>
<h2>AUTHORS</h2>
<p> The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <code><a rel="nofollow" href="http://avahi.org/">http://avahi.org/</a></code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-avahi-publish/">avahi-publish</a>(1)</code>, <code><a href="/docs/linux/man/1-avahi-resolve/">avahi-resolve</a>(1)</code>, <code><a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8)</code></p>
<h2>COMMENTS</h2>
<p> This man page was written using <code>xml2man(1)</code> by Oliver Kurth. </p>
