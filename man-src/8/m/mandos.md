---
title: "mandos(8)"
name: "mandos"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandos/"
description: "mandos – Gives encrypted passwords to authenticated Mandos clients"
---

<p>mandos – Gives encrypted passwords to authenticated Mandos clients</p> <h2>SYNOPSIS</h2>
<p>mandos [--interface NAME | -i NAME] [--address ADDRESS | -a ADDRESS] [--port PORT | -p PORT] [--priority PRIORITY] [--servicename NAME] [--configdir DIRECTORY] [--debug] [--debuglevel LEVEL] [--no-dbus] [--no-ipv6] [--no-restore] [--statedir DIRECTORY] [--socket FD] [--foreground] [--no-zeroconf]</p><p>mandos {--help | -h}</p><p>mandos --version</p><p>mandos --check</p><h2>DESCRIPTION</h2>
<p><b>mandos</b> is a server daemon which handles incoming requests for passwords for a pre-defined list of client host computers. For an introduction, see <b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos). The Mandos server uses Zeroconf to announce itself on the local network, and uses TLS to communicate securely with and to authenticate the clients. The Mandos server uses IPv6 to allow Mandos clients to use IPv6 link-local addresses, since the clients will probably not have any other addresses configured (see the section called “OVERVIEW”). Any authenticated client is then given the stored pre-encrypted password for that specific client.</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Show a help message and exit</p>
<p><b>--interface</b> <i>NAME</i>, <b>-i</b> <i>NAME</i></p>
<p>If this is specified, the server will only announce the service and listen to requests on the specified network interface. Default is to use all available interfaces. <i>Note:</i> a failure to bind to the specified interface is not considered critical, and the server will not exit, but instead continue normally.</p>
<p><b>--address </b><b></b><i>ADDRESS</i>, <b>-a </b><b></b><i>ADDRESS</i></p>
<p>If this option is used, the server will only listen to the specified IPv6 address. If a link-local address is specified, an interface should be set, since a link-local address is only valid on a single interface. By default, the server will listen to all available addresses. If set, this must normally be an IPv6 address; an IPv4 address can only be specified using IPv4-mapped IPv6 address syntax: “::FFFF:192.0.2.3”. (Only if IPv6 usage is <i>disabled</i> (see below) must this be an IPv4 address.)</p>
<p><b>--port </b><b></b><i>PORT</i>, <b>-p </b><b></b><i>PORT</i></p>
<p>If this option is used, the server will bind to that port. By default, the server will listen to an arbitrary port given by the operating system.</p>
<p><b>--check</b></p>
<p>Run the server’s self-tests. This includes any unit tests, etc.</p>
<p><b>--debug</b></p>
<p>If the server is run in debug mode, it will run in the foreground and print a lot of debugging information. The default is to <i>not</i> run in debug mode.</p>
<p><b>--debuglevel </b><b></b><i>LEVEL</i></p>
<p>Set the debugging log level. <i>LEVEL</i> is a string, one of “CRITICAL”, “ERROR”, “WARNING”, “INFO”, or “DEBUG”, in order of increasing verbosity. The default level is “WARNING”.</p>
<p><b>--priority </b><b></b><i> PRIORITY</i></p>
<p>GnuTLS priority string for the TLS handshake. The default is</p><p>“SECURE128:!CTYPE-X.509:+CTYPE-RAWPK:!RSA:!VERS-ALL:+VERS-TLS1.3:%PROFILE_ULTRA” when using raw public keys in TLS, and “SECURE256:!CTYPE-X.509:+CTYPE-OPENPGP:!RSA:+SIGN-DSA-SHA256” when using OpenPGP keys in TLS,. See <b><a href="/docs/linux/man/3-gnutls_priority_init/">gnutls_priority_init</a></b>(3) for the syntax. <i>Warning</i>: changing this may make the TLS handshake fail, making server-client communication impossible. Changing this option may also make the network traffic decryptable by an attacker.</p> <p><b>--servicename </b><b></b><i>NAME</i></p>
<p>Zeroconf service name. The default is “Mandos”. This only needs to be changed if for some reason is would be necessary to run more than one server on the same <i>host</i>. This would not normally be useful. If there are name collisions on the same <i>network</i>, the newer server will automatically rename itself to “Mandos #2”, and so on; therefore, this option is not needed in that case.</p>
<p><b>--configdir </b><b></b><i>DIRECTORY</i></p>
<p>Directory to search for configuration files. Default is “/etc/mandos”. See <b>mandos.conf</b>(5) and <b>mandos-clients.conf</b>(5).</p>
<p><b>--version</b></p>
<p>Prints the program version and exit.</p>
<p><b>--no-dbus</b></p>
<p>This option controls whether the server will provide a D-Bus system bus interface. The default is to provide such an interface.</p><p>See also the section called “D-BUS INTERFACE”.</p> <p><b>--no-ipv6</b></p>
<p>This option controls whether the server will use IPv6 sockets and addresses. The default is to use IPv6. This option should <i>never</i> normally be turned off, <i>even in IPv4-only environments</i>. This is because <b>mandos-client</b>(8mandos) will normally use IPv6 link-local addresses, and will not be able to find or connect to the server if this option is turned off. <i>Only advanced users should consider changing this option</i>.</p>
<p><b>--no-restore</b></p>
<p>This option controls whether the server will restore its state from the last time it ran. Default is to restore last state.</p><p>See also the section called “PERSISTENT STATE”.</p> <p><b>--statedir </b><b></b><i>DIRECTORY</i></p>
<p>Directory to save (and restore) state in. Default is “/var/lib/mandos”.</p>
<p><b>--socket </b><b></b><i>FD</i></p>
<p>If this option is used, the server will not create a new network socket, but will instead use the supplied file descriptor. By default, the server will create a new network socket.</p>
<p><b>--foreground</b></p>
<p>This option will make the server run in the foreground and not write a PID file. The default is to <i>not</i> run in the foreground, except in <b>debug</b> mode, which implies this option.</p>
<p><b>--no-zeroconf</b></p>
<p>This option controls whether the server will announce its existence using Zeroconf. Default is to use Zeroconf. If Zeroconf is not used, a <b>port</b> number or a <b>socket</b> is required.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program is the server part. It is a normal server program and will run in a normal system environment, not in an initial RAM disk environment.</p> <h2>NETWORK PROTOCOL</h2>
<p>The Mandos server announces itself as a Zeroconf service of type “_mandos._tcp”. The Mandos client connects to the announced address and port, and sends a line of text where the first whitespace-separated field is the protocol version, which currently is “1”. The client and server then start a TLS protocol handshake with a slight quirk: the Mandos server program acts as a TLS “client” while the connecting Mandos client acts as a TLS “server”. The Mandos client must supply a TLS public key, and the key ID of this public key is used by the Mandos server to look up (in a list read from clients.conf at start time) which binary blob to give the client. No other authentication or authorization is done by the server.</p>
<p><b>Table 1. Mandos Protocol (Version 1)</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Mandos Client</b></td> <td><b>Direction</b></td> <td><b>Mandos Server</b></td> </tr> <tr> <td>Connect</td> <td>-&gt;</td> <td> </td> </tr> <tr> <td>“1\r\n”</td> <td>-&gt;</td> <td> </td> </tr> <tr> <td>TLS handshake <i>as TLS </i><i>“server”</i><i> 	</i></td> <td>&lt;-&gt;</td> <td>TLS handshake <i>as TLS </i><i>“client”</i><i> 	</i></td> </tr> <tr> <td>Public key (part of TLS handshake)</td> <td>-&gt;</td> <td> </td> </tr> <tr> <td> </td> <td>&lt;-</td> <td>Binary blob (client will assume OpenPGP data)</td> </tr> <tr> <td> </td> <td>&lt;-</td> <td>Close</td> </tr>
</table>
 <h2>CHECKING</h2>
<p>The server will, by default, continually check that the clients are still up. If a client has not been confirmed as being up for some time, the client is assumed to be compromised and is no longer eligible to receive the encrypted password. (Manual intervention is required to re-enable a client.) The timeout, extended timeout, checker program, and interval between checks can be configured both globally and per client; see <br/> <b>mandos-clients.conf</b>(5).</p> <h2>APPROVAL</h2>
<p>The server can be configured to require manual approval for a client before it is sent its secret. The delay to wait for such approval and the default action (approve or deny) can be configured both globally and per client; see <b>mandos-clients.conf</b>(5). By default all clients will be approved immediately without delay.</p>
<p>This can be used to deny a client its secret if not manually approved within a specified time. It can also be used to make the server delay before giving a client its secret, allowing optional manual denying of this specific client.</p> <h2>LOGGING</h2>
<p>The server will send log message with various severity levels to /dev/log. With the <b>--debug</b> option, it will log even more messages, and also show them on the console.</p> <h2>PERSISTENT STATE</h2>
<p>Client settings, initially read from clients.conf, are persistent across restarts, and run-time changes will override settings in clients.conf. However, if a setting is <i>changed</i> (or a client added, or removed) in clients.conf, this will take precedence.</p> <h2>D-BUS INTERFACE</h2>
<p>The server will by default provide a D-Bus system bus interface. This interface will only be accessible by the root user or a Mandos-specific user, if such a user exists. For documentation of the D-Bus API, see the file DBUS-API.</p> <h2>EXIT STATUS</h2>
<p>The server will exit with a non-zero exit status only when a critical error is encountered.</p> <h2>ENVIRONMENT</h2>
<p><b>PATH</b></p>
<p>To start the configured checker (see the section called “CHECKING”), the server uses /bin/sh, which in turn uses <i>PATH</i> to search for matching commands if an absolute path is not given. See <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1).</p> <h2>FILES</h2>
<p>Use the <b>--configdir</b> option to change where <b>mandos</b> looks for its configurations files. The default file names are listed here.</p>
<p>/etc/mandos/mandos.conf</p>
<p>Server-global settings. See <b>mandos.conf</b>(5) for details.</p>
<p>/etc/mandos/clients.conf</p>
<p>List of clients and client-specific settings. See <b>mandos-clients.conf</b>(5) for details.</p>
<p>/run/mandos.pid</p>
<p>The file containing the process id of the <b>mandos</b> process started last. <i>Note:</i> If the /run directory does not exist, /var/run/mandos.pid will be used instead.</p>
<p>/var/lib/mandos</p>
<p>Directory where persistent state will be saved. Change this with the <b>--statedir</b> option. See also the <b>--no-restore</b> option.</p>
<p>/dev/log</p>
<p>The Unix domain socket to where local syslog messages are sent.</p>
<p>/bin/sh</p>
<p>This is used to start the configured checker command for each client. See <b>mandos-clients.conf</b>(5) for details.</p> <h2>BUGS</h2>
<p>This server might, on especially fatal errors, emit a Python backtrace. This could be considered a feature.</p>
<p>There is no fine-grained control over logging and debug output.</p>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>Normal invocation needs no options:</p>
<p><b>mandos</b></p>
<p>Run the server in debug mode, read configuration files from the ~/mandos directory, and use the Zeroconf service name “Test” to not collide with any other official Mandos server on this host:</p>
<p><b>mandos --debug --configdir ~/mandos --servicename Test</b></p>
<p>Run the server normally, but only listen to one interface and only on the link-local address on that interface:</p>
<p><b>mandos --interface eth7 --address fe80::aede:48ff:fe71:f6f2</b></p> <h2>SECURITY</h2> <h3>SERVER</h3>
<p>Running this <b>mandos</b> server program should not in itself present any security risk to the host computer running it. The program switches to a non-root user soon after startup.</p> <h3>CLIENTS</h3>
<p>The server only gives out its stored data to clients which does have the correct key ID of the stored key ID. This is guaranteed by the fact that the client sends its public key in the TLS handshake; this ensures it to be genuine. The server computes the key ID of the key itself and looks up the key ID in its list of clients. The clients.conf file (see <b>mandos-clients.conf</b>(5)) <i>must</i> be made non-readable by anyone except the user starting the server (usually root).</p>
<p>As detailed in the section called “CHECKING”, the status of all client computers will continually be checked and be assumed compromised if they are gone for too long.</p>
<p>For more details on client-side security, see <b>mandos-client</b>(8mandos).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b>mandos-clients.conf</b>(5), <b>mandos.conf</b>(5), <b>mandos-client</b>(8mandos), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1)</p>
<p><b>Zeroconf</b>[1]</p>
<p>Zeroconf is the network protocol standard used by clients for finding this Mandos server on the local network.</p>
<p><b>Avahi</b>[2]</p>
<p>Avahi is the library this server calls to implement Zeroconf service announcements.</p>
<p><b>GnuTLS</b>[3]</p>
<p>GnuTLS is the library this server uses to implement TLS for communicating securely with the client, and at the same time confidently get the client’s public key.</p>
<p>RFC 4291: IP Version 6 Addressing Architecture</p> <p>Section 2.2: Text Representation of Addresses</p>

<p>Section 2.5.5.2: IPv4-Mapped IPv6 Address</p>

<p>Section 2.5.6, Link-Local IPv6 Unicast Addresses</p>
<p>The clients use IPv6 link-local addresses, which are immediately usable since a link-local address is automatically assigned to a network interfaces when it is brought up.</p> <p>RFC 5246: The Transport Layer Security (TLS) Protocol Version 1.2</p>
<p>TLS 1.2 is the protocol implemented by GnuTLS.</p>
<p>RFC 4880: OpenPGP Message Format</p>
<p>The data sent to clients is binary encrypted OpenPGP data.</p>
<p>RFC 7250: Using Raw Public Keys in Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS)</p>
<p>This is implemented by GnuTLS version 3.6.6 and is, if present, used by this server so that raw public keys can be used.</p>
<p>RFC 6091: Using OpenPGP Keys for Transport Layer Security (TLS) Authentication</p>
<p>This is implemented by GnuTLS before version 3.6.0 and is, if present, used by this server so that OpenPGP keys can be used.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2022 Teddy Hogeborn, Björn Påhlsson <br/>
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
<dl> 
<dt> 2.</dt> 
<dd>Avahi</dd>
</dl>
<p>https://www.avahi.org/</p>
<dl> 
<dt> 3.</dt> 
<dd>GnuTLS</dd>
</dl>
<p>https://gnutls.org/</p>
