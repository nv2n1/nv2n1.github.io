---
title: "mandos.conf(5)"
name: "mandos-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mandos-conf/"
description: "mandos.conf – Configuration file for the Mandos server"
---

<p>mandos.conf – Configuration file for the Mandos server</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/mandos/mandos.conf</code></pre><h2>DESCRIPTION</h2>
<p>The file /etc/mandos/mandos.conf is a configuration file for <b>mandos</b>(8), and is read by it at startup. The configuration file starts with “[DEFAULT]” on a line by itself, followed by any number of “<i></i><i>option</i>=<i>value</i>” entries, with continuations in the style of RFC 822. “<i></i><i>option</i>: <i>value</i>” is also accepted. Note that leading whitespace is removed from values. Lines beginning with “#” or “;” are ignored and may be used to provide comments.</p> <h2>OPTIONS</h2>
<p><b>interface</b><b> = </b><b></b><i>NAME</i></p>
<p>If this is specified, the server will only announce the service and listen to requests on the specified network interface. Default is to use all available interfaces. <i>Note:</i> a failure to bind to the specified interface is not considered critical, and the server will not exit, but instead continue normally.</p>
<p><b>address</b><b> = </b><b></b><i>ADDRESS</i></p>
<p>If this option is used, the server will only listen to the specified IPv6 address. If a link-local address is specified, an interface should be set, since a link-local address is only valid on a single interface. By default, the server will listen to all available addresses. If set, this must normally be an IPv6 address; an IPv4 address can only be specified using IPv4-mapped IPv6 address syntax: “::FFFF:192.0.2.3”. (Only if IPv6 usage is <i>disabled</i> (see below) must this be an IPv4 address.)</p>
<p><b>port</b><b> = </b><b></b><i>NUMBER</i></p>
<p>If this option is used, the server will bind to that port. By default, the server will listen to an arbitrary port given by the operating system.</p>
<p><b>debug</b><b> = </b><b>{ </b><b>1</b><b> | </b><b>yes</b><b> | </b><b>true</b><b> | </b><b>on</b><b> | </b><b>0</b><b> | </b><b>no</b><b> | </b><b>false</b><b> | </b><b>off</b><b> }</b></p>
<p>If the server is run in debug mode, it will run in the foreground and print a lot of debugging information. The default is to <i>not</i> run in debug mode.</p>
<p><b>priority</b><b> = </b><b></b><i>STRING</i></p>
<p>GnuTLS priority string for the TLS handshake. The default is</p><p>“SECURE128:!CTYPE-X.509:+CTYPE-RAWPK:!RSA:!VERS-ALL:+VERS-TLS1.3:%PROFILE_ULTRA” when using raw public keys in TLS, and “SECURE256:!CTYPE-X.509:+CTYPE-OPENPGP:!RSA:+SIGN-DSA-SHA256” when using OpenPGP keys in TLS,. See <b><a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a></b>(3) for the syntax. <i>Warning</i>: changing this may make the TLS handshake fail, making server-client communication impossible. Changing this option may also make the network traffic decryptable by an attacker.</p> <p><b>servicename</b><b> = </b><b></b><i>NAME</i></p>
<p>Zeroconf service name. The default is “Mandos”. This only needs to be changed if for some reason is would be necessary to run more than one server on the same <i>host</i>. This would not normally be useful. If there are name collisions on the same <i>network</i>, the newer server will automatically rename itself to “Mandos #2”, and so on; therefore, this option is not needed in that case.</p>
<p><b>use_dbus</b><b> = </b><b>{ </b><b>1</b><b> | </b><b>yes</b><b> | </b><b>true</b><b> | </b><b>on</b><b> | </b><b>0</b><b> | </b><b>no</b><b> | </b><b>false</b><b> | </b><b>off</b><b> }</b></p>
<p>This option controls whether the server will provide a D-Bus system bus interface. The default is to provide such an interface.</p>
<p><b>use_ipv6</b><b> = </b><b>{ </b><b>1</b><b> | </b><b>yes</b><b> | </b><b>true</b><b> | </b><b>on</b><b> | </b><b>0</b><b> | </b><b>no</b><b> | </b><b>false</b><b> | </b><b>off</b><b> }</b></p>
<p>This option controls whether the server will use IPv6 sockets and addresses. The default is to use IPv6. This option should <i>never</i> normally be turned off, <i>even in IPv4-only environments</i>. This is because <b>mandos-client</b>(8mandos) will normally use IPv6 link-local addresses, and will not be able to find or connect to the server if this option is turned off. <i>Only advanced users should consider changing this option</i>.</p>
<p><b>restore</b><b> = </b><b>{ </b><b>1</b><b> | </b><b>yes</b><b> | </b><b>true</b><b> | </b><b>on</b><b> | </b><b>0</b><b> | </b><b>no</b><b> | </b><b>false</b><b> | </b><b>off</b><b> }</b></p>
<p>This option controls whether the server will restore its state from the last time it ran. Default is to restore last state.</p>
<p><b>statedir</b><b> = </b><b></b><i>DIRECTORY</i></p>
<p>Directory to save (and restore) state in. Default is “/var/lib/mandos”.</p>
<p><b>socket</b><b> = </b><b></b><i>NUMBER</i></p>
<p>If this option is used, the server will not create a new network socket, but will instead use the supplied file descriptor. By default, the server will create a new network socket.</p> <h2>FILES</h2>
<p>The file described here is /etc/mandos/mandos.conf</p> <h2>BUGS</h2>
<p>The [DEFAULT] is necessary because the Python built-in module ConfigParser requires it.</p>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>No options are actually required:</p>
 <pre>[DEFAULT]
      </pre> <p>An example using all the options:</p>
 <pre>[DEFAULT]
# A configuration example
interface = enp1s0
address = fe80::aede:48ff:fe71:f6f2
port = 1025
debug = True
priority = SECURE128:!CTYPE-X.509:+CTYPE-RAWPK:!RSA:!VERS-ALL:+VERS-TLS1.3:%PROFILE_ULTRA
servicename = Daena
use_dbus = False
use_ipv6 = True
restore = True
statedir = /var/lib/mandos
      </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b><a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a></b>(3), <b>mandos</b>(8), <b>mandos-clients.conf</b>(5)</p>
<p>RFC 4291: IP Version 6 Addressing Architecture</p> <p>Section 2.2: Text Representation of Addresses</p>

<p>Section 2.5.5.2: IPv4-Mapped IPv6 Address</p>

<p>Section 2.5.6, Link-Local IPv6 Unicast Addresses</p>
<p>The clients use IPv6 link-local addresses, which are immediately usable since a link-local addresses is automatically assigned to a network interface when it is brought up.</p> <p><b>Zeroconf</b>[1]</p>
<p>Zeroconf is the network protocol standard used by clients for finding the Mandos server on the local network.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2024 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Zeroconf</dd>
</dl>
<p>http://www.zeroconf.org/</p>
