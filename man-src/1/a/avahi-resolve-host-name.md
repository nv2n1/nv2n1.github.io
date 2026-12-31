---

title: "avahi-resolve-host-name(1)"
name: "avahi-resolve-host-name"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avahi-resolve-host-name/"
description: "avahi-resolve – Resolve one or more mDNS/DNS host name(s) to IP address(es) (and vice versa) using the Avahi daemon"
---

<p>avahi-resolve – Resolve one or more mDNS/DNS host name(s) to IP address(es) (and vice versa) using the Avahi daemon</p> <h2>SYNOPSIS</h2>
<p>avahi-resolve --name host-name ...</p><p>avahi-resolve-host-name host-name ...</p><p>avahi-resolve --address address ...</p><p>avahi-resolve-address address ...</p><h2>DESCRIPTION</h2>
<p>Resolve one or more mDNS/DNS host name(s) to IP address(es) (and vice versa) using the Avahi daemon.</p> <h2>OPTIONS</h2>
<p>When passing -n, specify one or more fully qualified mDNS/DNS host name(s) (e.g. &quot;foo.local&quot;) to resolve into IP addresses on the command line. When passing -a, specify one or more IP address to resolve into host names.</p>
<p>avahi-resolve-host-name is equivalent to avahi-resolve --name.</p>
<p>avahi-resolve-address is equivalent to avahi-resolve --address.</p>
<dl> 
<dt><b>-n | --name</b></dt> 
<dd>Translate one or more fully qualified host names into addresses.</dd> 
<dt><b>-a | --address</b></dt> 
<dd>Translate one or more addresses into fully qualified host names.</dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>-6</b></dt> 
<dd>When resolving a host name, look for IPv6 addresses exclusively.</dd> 
<dt><b>-4</b></dt> 
<dd>When resolving a host name, look for IPv4 addresses exclusively.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-V | --version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-avahi-publish-address/">avahi-publish-address</a>(1)</b>, <b><a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8)</b></p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
