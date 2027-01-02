---
title: "mdnsd.service(5)"
name: "mdnsd-service"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdnsd-service/"
description: "mdnsd.service – mdnsd service configuration file"
---

<p><code>mdnsd.service</code> – mdnsd service configuration file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/etc/mdns.d/*.service</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mdnsd</code> needs at least one .service file to actively announce itself. The systems that <code>mdnsd</code> targets usually have an SSH or HTTP/HTTPS service, which can be located by end-users with mDNS-SD. E.g., <code>mdnsd</code> may be embedded in your printer, an access point, an industrial switch, or other headless network connected device.</p>
<p>Services are defined one per .service file and only two fields are mandatory:</p>
<dl> 
<dt><code>type</code> <var>TYPE</var></dt> 
<dd>The <var>TYPE</var> can be any service type from /etc/services, prefixed with an underscore. E.g., 'ipp' is port 631/tcp, which gives the type <code>_ipp._tcp</code></dd> 
<dt><code>port</code> <var>PORT</var></dt> 
<dd>The port is the UDP or TCP port to announce. This can also be found in the file /etc/services.</dd>
</dl>
<p>There are also a few optional fields supported, see below for examples:</p>
<dl> 
<dt><code>name</code> <var>STRING</var></dt> 
<dd>Free form string to describe service. Usually what is presented to end users by discovery agents.</dd> 
<dt><code>txt</code> <var>STRING</var></dt> 
<dd>Text records are free-form strings that are included in service announcements. Useful for announcing meta data about your service. A <var>STRING</var> with no ‘<code>=</code>’ is announced as a value-less boolean key, per RFC 6763.</dd> 
<dt><code>target</code> <var>HOST</var></dt> 
<dd>Host name to announce as the target of the service's <b>SRV</b> record, i.e., the host the service runs on. Defaults to the daemon's own host name, <var>hostname</var>.local, shared by all of its services. Per RFC 6763 the service <b>PTR</b> always points to the service instance, never to this host.</dd> 
<dt><code>cname</code> <var>HOST</var></dt> 
<dd>Announce an alias (<b>CNAME</b>) for the host, e.g., <var>home.local</var>, so the service can also be reached under a short, friendly name. The alias resolves to the same address as the <code>target</code> host.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This section has some examples of mDNS service definitions.</p> <h3>SSH</h3> <pre># mDNS-SD advertisement of SSH service
type _ssh._tcp
port 22</pre> <h3>FTP</h3> <pre># mDNS-SD advertisement of FTP service
name Troglobit FTP Server
type _ftp._tcp
port 21
txt server=uftpd
txt version=2.6</pre> <h3>HTTP</h3> <pre># mDNS-SD advertisement of HTTP service
type _http._tcp
port 80
txt server=merecat
txt version=2.31
cname home.local</pre> <h3>Printer</h3> <pre># mDNS-SD advertisement of foo._printer._tcp.local.
type _printer._tcp
port 515</pre> <h3>IPP</h3> <pre># mDNS-SD advertisement of foo._ipp._tcp.local.
type _ipp._tcp
port 631</pre> <h2>FILES</h2>
<dl> 
<dt>/etc/services</dt> 
<dd>List of standard service definitions in UNIX</dd>
</dl> <h2>SEE ALSO</h2>
<p>mquery(1), mdnsd(8)</p> <h2>AUTHORS</h2>
<p>This mDNS-SD implementation was initially developed by Jeremie Miller ⟨jer@jabber.org⟩ in 2003. Much later <br/> Joachim Wiberg ⟨troglobit@gmail.com⟩ adopted it for further development and maintenance <code>mdnsd.service</code> at <a href="https://github.com/troglobit/mdnsd">GitHub</a></p>
