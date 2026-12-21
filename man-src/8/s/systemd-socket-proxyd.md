---
title: "systemd-socket-proxyd(8)"
name: "systemd-socket-proxyd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-socket-proxyd/"
description: "systemd-socket-proxyd – Bidirectionally proxy local sockets to another (possibly remote) socket"
---

<p>systemd-socket-proxyd – Bidirectionally proxy local sockets to another (possibly remote) socket</p> <h2>SYNOPSIS</h2>
<p>systemd-socket-proxyd [OPTIONS...] HOST:PORT</p><p>systemd-socket-proxyd [OPTIONS...] UNIX-DOMAIN-SOCKET-PATH</p><h2>DESCRIPTION</h2>
<p><b>systemd-socket-proxyd</b> is a generic socket-activated network socket forwarder proxy daemon for IPv4, IPv6 and UNIX stream sockets. It may be used to bi-directionally forward traffic from a local listening socket to a local or remote destination socket.</p>
<p>One use of this tool is to provide socket activation support for services that do not natively support socket activation. On behalf of the service to activate, the proxy inherits the socket from systemd, accepts each client connection, opens a connection to a configured server for each client, and then bidirectionally forwards data between the two.</p>
<p>This utility's behavior is similar to <b><a href="/docs/linux/man/1-socat/">socat</a></b>(1). The main differences for <b>systemd-socket-proxyd</b> are support for socket activation with &quot;Accept=no&quot; and an event-driven design that scales better with the number of connections.</p>
<p>Note that <b>systemd-socket-proxyd</b> will not forward socket side channel information, i.e. will not forward <b>SCM_RIGHTS</b>, <b>SCM_CREDENTIALS</b>, <b>SCM_SECURITY</b>, <b>SO_PEERCRED</b>, <b>SO_PEERPIDFD</b>, <b>SO_PEERSEC</b>, <b>SO_PEERGROUPS</b> and similar.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--connections-max=</b>, <b>-c</b></p>
<p>Sets the maximum number of simultaneous connections, defaults to 256. If the limit of concurrent connections is reached further connections will be refused.</p><p>Added in version 233.</p> <p><b>--exit-idle-time=</b></p>
<p>Sets the time before exiting when there are no connections, defaults to <b>infinity</b>. Takes a unit-less value in seconds, or a time span value such as &quot;5min 20s&quot;.</p><p>Added in version 246.</p> <p><b>--proxy-protocol=</b></p>
<p>Uses the <b>PROXY protocol</b>[1] to communicate with the server. This allows an appropriately configured server to know the real client IP address. Takes the version of the <b>PROXY protocol</b>[1] used, and only supports &quot;v1&quot; for now. Default is not to use a PROXY protocol.</p><p>Added in version 261.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2> <h3>Simple Example</h3>
<p>Use two services with a dependency and no namespace isolation.</p>
<p><b>Example 1. proxy-to-nginx.socket</b></p>
 <pre>[Socket]
ListenStream=80
[Install]
WantedBy=sockets.target</pre> <p><b>Example 2. proxy-to-nginx.service</b></p>
 <pre>[Unit]
Requires=nginx.service
After=nginx.service
Requires=proxy-to-nginx.socket
After=proxy-to-nginx.socket
[Service]
Type=notify
ExecStart=/usr/lib/systemd/systemd-socket-proxyd /run/nginx/socket
PrivateTmp=yes
PrivateNetwork=yes</pre> <p><b>Example 3. nginx.conf</b></p>
 <pre>[...]
server {
    listen       unix:/run/nginx/socket;
    [...]</pre> <p><b>Example 4. Enabling the proxy</b></p>
 <pre># systemctl enable --now proxy-to-nginx.socket
$ curl http://localhost:80/</pre> <p>If nginx.service has <i>StopWhenUnneeded=</i> set, then passing <b>--exit-idle-time=</b> to <b>systemd-socket-proxyd</b> allows both services to stop during idle periods.</p> <h3>Namespace Example</h3>
<p>Similar as above, but runs the socket proxy and the main service in the same private namespace, assuming that nginx.service has <i>PrivateTmp=</i> and <i>PrivateNetwork=</i> set, too.</p>
<p><b>Example 5. proxy-to-nginx.socket</b></p>
 <pre>[Socket]
ListenStream=80
[Install]
WantedBy=sockets.target</pre> <p><b>Example 6. proxy-to-nginx.service</b></p>
 <pre>[Unit]
Requires=nginx.service
After=nginx.service
Requires=proxy-to-nginx.socket
After=proxy-to-nginx.socket
JoinsNamespaceOf=nginx.service
[Service]
Type=notify
ExecStart=/usr/lib/systemd/systemd-socket-proxyd 127.0.0.1:8080
PrivateTmp=yes
PrivateNetwork=yes</pre> <p><b>Example 7. nginx.conf</b></p>
 <pre>[...]
server {
    listen       8080;
    [...]</pre> <p><b>Example 8. Enabling the proxy</b></p>
 <pre># systemctl enable --now proxy-to-nginx.socket
$ curl http://localhost:80/</pre> <h3>PROXY protocol example with nginx</h3>
<p>systemd-socket-proxyd and nginx using the PROXY protocol</p>
<p><b>Example 9. proxy-to-nginx.socket</b></p>
 <pre>[Socket]
ListenStream=80
[Install]
WantedBy=sockets.target</pre> <p><b>Example 10. proxy-to-nginx.service</b></p>
 <pre>[Unit]
Requires=nginx.service
After=nginx.service
Requires=proxy-to-nginx.socket
After=proxy-to-nginx.socket
[Service]
Type=notify
ExecStart=/usr/lib/systemd/systemd-socket-proxyd --proxy-protocol=v1 /run/nginx/socket
PrivateTmp=yes
PrivateNetwork=yes</pre> <p><b>Example 11. nginx.conf</b></p>
 <pre>[...]
server {
    listen         unix:/run/nginx/socket proxy_protocol;
    real_ip_header proxy_protocol;
    [...]</pre> <p><b>Example 12. Enabling the proxy</b></p>
 <pre># systemctl enable --now proxy-to-nginx.socket
$ curl http://localhost:80/</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.socket</b>(5), <b>systemd.service</b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-socat/">socat</a></b>(1), <b>nginx</b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b>PROXY protocol specification</b>[1], <b>nginx: Accepting the PROXY Protocol</b>[2]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>PROXY protocol</dd>
</dl>
<p>https://www.haproxy.org/download/1.8/doc/proxy-protocol.txt</p>
<dl> 
<dt> 2.</dt> 
<dd>nginx: Accepting the PROXY Protocol</dd>
</dl>
<p>https://docs.nginx.com/nginx/admin-guide/load-balancer/using-proxy-protocol/</p>
